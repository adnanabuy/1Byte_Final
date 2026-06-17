import numpy as np
from gnuradio import gr

class blk(gr.basic_block):
    def __init__(self, fft_len=64, cp_len=16, preamble_stride_syms=6, preamble_repeat=3, preamble_scale=1.50, data_carriers='[-26,-25,-24,-23,-22,-20,-19,-18,-17,-16,-15,-14,-13,-12,-11,-10,-9,-8,-6,-5,-4,-3,-2,-1,1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26]'):
        self.fft_len = int(fft_len)
        self.cp_len = int(cp_len)
        self.sym_len = self.fft_len + self.cp_len
        self.preamble_stride_syms = max(1, int(preamble_stride_syms))
        self.preamble_repeat = max(1, int(preamble_repeat))
        self.preamble_scale = float(preamble_scale)
        if isinstance(data_carriers, str):
            self.data_carriers = list(eval(data_carriers, {}, {}))
        else:
            self.data_carriers = list(data_carriers)
        self._make_preamble()
        self.pending = self._new_preamble_pending()
        self.data_remaining = self.preamble_stride_syms * self.sym_len
        gr.basic_block.__init__(self, name='tx_true_preamble_insert_v36',
            in_sig=[np.complex64], out_sig=[np.complex64])

    def _make_preamble(self):
        pre_bits = [1,1,1,1,-1,-1,1,-1,1,-1,1,-1,1,1,-1,-1,1,-1,1,1,-1,1,-1,1,1,-1,-1,1,1,-1,1,-1,1,1,1,-1,-1,1,-1,1,1,-1,1,-1,-1,1,1,-1]
        bins = [c if c >= 0 else self.fft_len + c for c in self.data_carriers]
        freq = np.zeros(self.fft_len, dtype=np.complex64)
        use = min(len(pre_bits), len(bins))
        freq[np.array(bins[:use], dtype=np.int32)] = np.array(pre_bits[:use], dtype=np.float32).astype(np.complex64)
        td = np.fft.ifft(freq).astype(np.complex64)
        sym = np.concatenate([td[-self.cp_len:], td]).astype(np.complex64)
        self.preamble_symbol = (self.preamble_scale * sym).astype(np.complex64)

    def _new_preamble_pending(self):
        return np.tile(self.preamble_symbol, self.preamble_repeat).astype(np.complex64)

    def general_work(self, input_items, output_items):
        x = input_items[0]
        y = output_items[0]
        produced = 0
        consumed = 0
        while produced < len(y):
            if len(self.pending) > 0:
                n = min(len(self.pending), len(y) - produced)
                y[produced:produced+n] = self.pending[:n]
                produced += n
                self.pending = self.pending[n:]
                continue
            if self.data_remaining <= 0:
                self.pending = self._new_preamble_pending()
                self.data_remaining = self.preamble_stride_syms * self.sym_len
                continue
            if consumed >= len(x):
                break
            n = min(len(x) - consumed, len(y) - produced, self.data_remaining)
            if n <= 0:
                break
            y[produced:produced+n] = x[consumed:consumed+n]
            produced += n
            consumed += n
            self.data_remaining -= n
        self.consume(0, consumed)
        return produced
