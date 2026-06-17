import json
import os
import numpy as np
from gnuradio import gr

class blk(gr.sync_block):
    """Compare PAPR of the transmitted Polar-coded OFDM symbol against an
    uncoded OFDM reference generated from the same payload byte.

    Output 0: actual Polar-coded OFDM PAPR from the live TX chain.
    Output 1: reference uncoded OFDM PAPR, computed with the same FFT/CP,
              active subcarriers, BPSK mapping, Kyber permutation, and pilots.
    """
    def __init__(self, vector_len=80, input_payload_file='payload_samples/sample_text_payload_v62_1byte.txt',
                 session_json='kyber_ofdm_session_usrp.json', fft_len=64, cp_len=16, tx_bits=48,
                 data_carriers='[-26,-25,-24,-23,-22,-20,-19,-18,-17,-16,-15,-14,-13,-12,-11,-10,-9,-8,-6,-5,-4,-3,-2,-1,1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26]'):
        self.vector_len = int(vector_len)
        self.input_payload_file = str(input_payload_file)
        self.session_json = str(session_json)
        self.fft_len = int(fft_len)
        self.cp_len = int(cp_len)
        self.tx_bits = int(tx_bits)
        if isinstance(data_carriers, str):
            self.data_carriers = list(eval(data_carriers, {}, {}))
        else:
            self.data_carriers = list(data_carriers)
        self.n_subcarriers = len(self.data_carriers)
        self.bin_idx = np.array([c if c >= 0 else self.fft_len + c for c in self.data_carriers], dtype=np.int32)
        self.perm = self._load_perm()
        self.uncoded_papr_db = self._compute_uncoded_reference_papr()
        gr.sync_block.__init__(self,
            name='papr_compare_polar_vs_uncoded_tx',
            in_sig=[(np.complex64, self.vector_len)],
            out_sig=[np.float32, np.float32])

    def _papr_db(self, x):
        p = np.abs(x)**2
        return float(10.0*np.log10((np.max(p)+1e-12)/(np.mean(p)+1e-12)))

    def _load_payload_byte(self):
        try:
            with open(self.input_payload_file, 'rb') as f:
                data = f.read(1)
            if data:
                return data[0]
        except Exception:
            pass
        return 0x4B  # fallback K for the final stable demo

    def _load_perm(self):
        perm = np.arange(self.n_subcarriers, dtype=np.int32)
        try:
            if os.path.exists(self.session_json):
                with open(self.session_json, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                p = data.get('perm')
                if p is not None and len(p) == self.n_subcarriers:
                    perm = np.array(p, dtype=np.int32)
        except Exception:
            pass
        return perm

    def _pilot_bits(self):
        pilot_idx = np.arange(0, self.tx_bits, 3, dtype=np.int32)[:16]
        signs = []
        state = 0x35
        for _ in range(len(pilot_idx)):
            fb = ((state >> 5) ^ (state >> 3)) & 1
            state = ((state << 1) & 0x3F) | fb
            signs.append(1.0 if (state & 1) == 0 else -1.0)
        return pilot_idx, np.array([0 if s > 0 else 1 for s in signs], dtype=np.uint8)

    def _compute_uncoded_reference_papr(self):
        # Uncoded reference: raw payload bits are repeated/padded into the same
        # 32 data positions used by Polar(32,8), while the same 16 pilots are kept.
        b = self._load_payload_byte()
        raw8 = np.array([(b >> i) & 1 for i in range(7, -1, -1)], dtype=np.uint8)
        pilot_idx, pilot_bits = self._pilot_bits()
        mask = np.ones(self.tx_bits, dtype=bool)
        mask[pilot_idx] = False
        data_idx = np.nonzero(mask)[0].astype(np.int32)
        bits48 = np.zeros(self.tx_bits, dtype=np.uint8)
        bits48[data_idx] = np.resize(raw8, len(data_idx))
        bits48[pilot_idx] = pilot_bits
        bpsk = (1.0 - 2.0*bits48.astype(np.float32)).astype(np.complex64)
        # Apply the same Kyber/OQS carrier permutation used by the live branch.
        scrambled = bpsk[self.perm]
        freq = np.zeros(self.fft_len, dtype=np.complex64)
        freq[self.bin_idx] = scrambled
        td = np.fft.ifft(freq).astype(np.complex64)
        with_cp = np.concatenate([td[-self.cp_len:], td]).astype(np.complex64)
        return np.float32(self._papr_db(with_cp))

    def work(self, input_items, output_items):
        x = np.asarray(input_items[0], dtype=np.complex64)
        y_polar = output_items[0]
        y_uncoded = output_items[1]
        n = len(x)
        if n == 0:
            return 0
        p = np.abs(x)**2
        avg = np.mean(p, axis=1) + 1e-12
        peak = np.max(p, axis=1) + 1e-12
        y_polar[:n] = (10.0*np.log10(peak/avg)).astype(np.float32)
        y_uncoded[:n] = self.uncoded_papr_db
        return n
