import numpy as np
from gnuradio import gr

class blk(gr.sync_block):
    def __init__(self, fft_len=64):
        self.fft_len = int(fft_len)
        gr.sync_block.__init__(
            self,
            name='ifft64_v18',
            in_sig=[(np.complex64, self.fft_len)],
            out_sig=[(np.complex64, self.fft_len)],
        )

    def work(self, input_items, output_items):
        x = input_items[0]
        y = output_items[0]
        y[:] = np.fft.ifft(x, axis=1).astype(np.complex64)
        return len(y)
