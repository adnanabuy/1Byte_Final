import numpy as np
from gnuradio import gr

class blk(gr.interp_block):
    def __init__(self):
        gr.interp_block.__init__(self, name='bytes_to_bits_v21', in_sig=[np.uint8], out_sig=[np.uint8], interp=8)
    def work(self, input_items, output_items):
        x = input_items[0].astype(np.uint8)
        y = output_items[0]
        n = len(x)
        if len(y) < 8*n:
            n = len(y)//8
            x = x[:n]
        bits = ((x[:, None] >> np.arange(7,-1,-1,dtype=np.uint8)) & 1).astype(np.uint8).reshape(-1)
        y[:len(bits)] = bits
        return len(bits)
