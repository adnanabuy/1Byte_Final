import numpy as np
from gnuradio import gr

class blk(gr.sync_block):
    def __init__(self, fft_len=64, cp_len=16):
        self.fft_len = int(fft_len)
        self.cp_len = int(cp_len)
        self.out_len = self.fft_len + self.cp_len
        gr.sync_block.__init__(
            self,
            name='add_cp_v18',
            in_sig=[(np.complex64, self.fft_len)],
            out_sig=[(np.complex64, self.out_len)],
        )

    def work(self, input_items, output_items):
        x = input_items[0]
        y = output_items[0]
        y[:, :self.cp_len] = x[:, -self.cp_len:]
        y[:, self.cp_len:] = x
        return len(y)
