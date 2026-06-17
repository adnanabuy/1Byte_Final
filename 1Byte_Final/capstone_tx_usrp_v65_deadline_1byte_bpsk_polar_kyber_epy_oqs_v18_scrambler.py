import json
import os
import numpy as np
from gnuradio import gr

class blk(gr.sync_block):
    def __init__(self, n_subcarriers=48, session_json='kyber_ofdm_session_v20_oqs.json'):
        self.n_subcarriers = int(n_subcarriers)
        self.session_json = str(session_json)
        self.perm = np.arange(self.n_subcarriers, dtype=np.int32)
        self._load_session()
        gr.sync_block.__init__(
            self,
            name='oqs_v18_scrambler',
            in_sig=[(np.complex64, self.n_subcarriers)],
            out_sig=[(np.complex64, self.n_subcarriers)],
        )

    def _load_session(self):
        if not os.path.exists(self.session_json):
            return
        with open(self.session_json, 'r', encoding='utf-8') as f:
            data = json.load(f)
        if data.get('kem_mode') != 'liboqs':
            raise RuntimeError('session_json bukan hasil OQS nyata')
        perm = data.get('perm')
        if perm is None:
            return
        perm = np.array(perm, dtype=np.int32)
        if len(perm) != self.n_subcarriers:
            raise RuntimeError('perm length mismatch: expected %d got %d' % (self.n_subcarriers, len(perm)))
        self.perm = perm

    def work(self, input_items, output_items):
        x = input_items[0]
        y = output_items[0]
        y[:] = x[:, self.perm]
        return len(y)
