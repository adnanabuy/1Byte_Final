#!/usr/bin/env python3
from pathlib import Path
patterns = [
    'payload_rx_output*.txt',
    'payload_rx_output*.bin',
    'rx_v65_received_debug.txt',
    'rx_v64_received_debug.txt',
    'rx_v63_received_debug.txt',
    'v62txtdiag_*.bin',
    '*.log',
]
count = 0
for pat in patterns:
    for p in Path('.').glob(pat):
        try:
            p.unlink()
            print('deleted', p)
            count += 1
        except Exception as e:
            print('skip', p, e)
print('clean done, deleted', count, 'files')
