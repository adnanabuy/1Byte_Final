#!/usr/bin/env python3
from pathlib import Path
import sys

if len(sys.argv) < 2:
    print('Usage: python3 set_payload_1byte_FINAL.py K')
    sys.exit(1)

data = sys.argv[1].encode('utf-8')
if len(data) != 1:
    print('ERROR: mode FINAL_STABLE ini khusus 1 byte. Masukkan 1 karakter saja, contoh: K atau O')
    sys.exit(2)

Path('payload_samples').mkdir(exist_ok=True)
files = [
    Path('payload_samples/sample_text_payload_v62_1byte.txt'),
    Path('payload_samples/capstone_input.txt'),
    Path('sample_text_payload_v62_1byte.txt'),
    Path('sample_text_payload_v61_1byte.txt'),
]
for p in files:
    p.write_bytes(data)
    print(f'{p} -> {p.read_bytes()!r}')
print('Payload length = 1 byte')
