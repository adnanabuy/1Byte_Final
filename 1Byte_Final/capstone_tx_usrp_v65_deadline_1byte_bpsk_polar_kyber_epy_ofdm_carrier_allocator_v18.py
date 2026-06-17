import numpy as np
from gnuradio import gr

class blk(gr.sync_block):
    def __init__(self, fft_len=64, data_carriers='[-26,-25,-24,-23,-22,-20,-19,-18,-17,-16,-15,-14,-13,-12,-11,-10,-9,-8,-6,-5,-4,-3,-2,-1,1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26]'):
        self.fft_len = int(fft_len)
        if isinstance(data_carriers, str):
            self.data_carriers = list(eval(data_carriers, {}, {}))
        else:
            self.data_carriers = list(data_carriers)
        self.n_subcarriers = len(self.data_carriers)
        self.bin_idx = [c if c >= 0 else self.fft_len + c for c in self.data_carriers]
        gr.sync_block.__init__(
            self,
            name='ofdm_carrier_allocator_v18',
            in_sig=[(np.complex64, self.n_subcarriers)],
            out_sig=[(np.complex64, self.fft_len)],
        )

    def work(self, input_items, output_items):
        x = input_items[0]
        y = output_items[0]
        y[:] = 0
        y[:, self.bin_idx] = x
        return len(y)
