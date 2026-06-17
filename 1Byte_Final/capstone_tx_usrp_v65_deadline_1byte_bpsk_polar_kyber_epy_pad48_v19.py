import numpy as np
from gnuradio import gr

class blk(gr.sync_block):
    """V62 compliant pad: Polar(32,16) data bits + 16 distributed BPSK pilots.

    48 logical subcarriers are still BPSK. 32 subcarriers carry the Polar
    codeword; 16 evenly distributed pilots estimate common phase plus linear
    phase slope after Kyber inverse restore. This keeps BPSK + Polar + Kyber.
    """
    def __init__(self, polar_n=32, tx_bits=48):
        self.polar_n = int(polar_n)
        self.tx_bits = int(tx_bits)
        if self.polar_n != 32 or self.tx_bits != 48:
            raise RuntimeError('V62 expects Polar_N=32 and TX_Bits=48')
        self.pilot_idx = np.arange(0, self.tx_bits, 3, dtype=np.int32)[:16]
        mask = np.ones(self.tx_bits, dtype=bool)
        mask[self.pilot_idx] = False
        self.data_idx = np.nonzero(mask)[0].astype(np.int32)
        if len(self.data_idx) != self.polar_n:
            raise RuntimeError('V62 pilot/data index length mismatch')
        # Deterministic PN pilot signs; bit 0 => +1, bit 1 => -1.
        signs = []
        state = 0x35
        for _ in range(len(self.pilot_idx)):
            fb = ((state >> 5) ^ (state >> 3)) & 1
            state = ((state << 1) & 0x3F) | fb
            signs.append(1.0 if (state & 1) == 0 else -1.0)
        self.pilot_bits = np.array([0 if s > 0 else 1 for s in signs], dtype=np.uint8)
        gr.sync_block.__init__(self,
            name='distpilot_pad48_v62',
            in_sig=[(np.uint8, self.polar_n)],
            out_sig=[(np.uint8, self.tx_bits)])

    def work(self, input_items, output_items):
        x = input_items[0].astype(np.uint8) & 1
        y = output_items[0]
        y[:, :] = 0
        y[:, self.data_idx] = x[:, :self.polar_n]
        y[:, self.pilot_idx] = self.pilot_bits
        return len(y)
