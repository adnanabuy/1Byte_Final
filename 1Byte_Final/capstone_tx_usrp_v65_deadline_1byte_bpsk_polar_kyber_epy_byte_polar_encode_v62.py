import numpy as np
from gnuradio import gr

def polar_transform(u):
    x = u.copy().astype(np.uint8)
    N = len(x)
    stage = 1
    while stage < N:
        step = stage * 2
        for i in range(0, N, step):
            for j in range(stage):
                x[i+j] ^= x[i+j+stage]
        stage *= 2
    return x

class blk(gr.sync_block):
    """V62 compliant low-rate byte Polar encoder.

    One payload byte is encoded directly as Polar(32,8). The stream order is the
    byte order in the payload cycle. This is still data -> Polar Code -> BPSK ->
    Kyber scrambling. Sequence/CRC is intentionally removed for this diagnostic
    step because V57 showed the 4096-entry seq+byte+CRC codebook produced false
    byte decisions under the current RF phase/noise condition.
    """
    def __init__(self, payload_len=8, seq_mod=1, polar_n=32, info_len=16):
        self.payload_len = int(payload_len)
        self.seq_mod = int(seq_mod)
        self.polar_n = int(polar_n)
        # Keep the GRC parameter for compatibility, but force actual information
        # length to 8 payload bits for a lower-rate Polar(32,8) test.
        self.info_len = 8
        if self.payload_len != 8 or self.polar_n != 32:
            raise RuntimeError('V62 expects payload_len=8 and Polar_N=32')
        self.info_idx = np.arange(self.polar_n - self.info_len, self.polar_n, dtype=np.int32)
        gr.sync_block.__init__(self,
            name='byte_polar_encode_v62',
            in_sig=[(np.uint8, 8)],
            out_sig=[(np.uint8, 32)])

    def work(self, input_items, output_items):
        x = input_items[0].astype(np.uint8) & 1
        y = output_items[0]
        for i, row in enumerate(x):
            payload = row[:8]
            u = np.zeros(self.polar_n, dtype=np.uint8)
            u[self.info_idx] = payload
            y[i, :] = polar_transform(u)
        return len(y)
