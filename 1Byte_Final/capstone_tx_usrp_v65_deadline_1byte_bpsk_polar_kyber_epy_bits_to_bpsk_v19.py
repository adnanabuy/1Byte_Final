import numpy as np
from gnuradio import gr
class blk(gr.sync_block):
    def __init__(self,tx_bits=48):
        self.tx_bits=int(tx_bits)
        gr.sync_block.__init__(self,name='bits_to_bpsk_v19',in_sig=[(np.uint8,self.tx_bits)],out_sig=[(np.complex64,self.tx_bits)])
    def work(self,input_items,output_items):
        x=input_items[0].astype(np.uint8)&1; y=output_items[0]
        y[:]=(1.0-2.0*x).astype(np.float32)+0j
        return len(y)
