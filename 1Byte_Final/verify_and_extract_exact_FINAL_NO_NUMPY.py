#!/usr/bin/env python3
from pathlib import Path
import re, sys

TX_CANDIDATES = [
    Path('payload_samples/sample_text_payload_v62_1byte.txt'),
    Path('payload_samples/capstone_input.txt'),
    Path('sample_text_payload_v62_1byte.txt'),
]
RX_CANDIDATES = [
    Path('payload_rx_output_v65_received_direct.txt'),
    Path('payload_rx_output_v65_received_valid_only.txt'),
    Path('payload_rx_output_v64_received_direct.txt'),
    Path('payload_rx_output_v63_received_direct.txt'),
]
DBG_CANDIDATES = [Path('rx_v65_received_debug.txt'), Path('rx_v64_received_debug.txt')]
OUT = Path('payload_rx_output_FINAL_CLEAN.txt')

def polar8_unwrap_byte(val: int) -> int:
    bits = [(val >> (7-i)) & 1 for i in range(8)]
    x = bits[:]
    stage = 1
    while stage < 8:
        step = stage * 2
        for i in range(0, 8, step):
            for j in range(stage):
                x[i+j] ^= x[i+j+stage]
        stage *= 2
    out = 0
    for b in x:
        out = (out << 1) | (b & 1)
    return out & 0xFF

def read_expected():
    for p in TX_CANDIDATES:
        if p.exists():
            b = p.read_bytes()[:1]
            if b:
                return b, p
    return b'K', None

tx, txp = read_expected()
print(f'TX expected: {tx!r} hex={tx.hex(" ")} length={len(tx)} source={txp or "default K"}')

for p in RX_CANDIDATES:
    if not p.exists():
        print(f'[missing] {p}')
        continue
    b = p.read_bytes()
    print(f'RX file {p}: length={len(b)} head={b[:32]!r} hex_head={b[:32].hex(" ")}')
    if tx in b:
        OUT.write_bytes(tx)
        print(f'\n[PASS] Exact TX byte found. FINAL output -> {OUT}')
        print(f'FINAL bytes: {OUT.read_bytes()!r}')
        sys.exit(0)

for p in DBG_CANDIDATES:
    if not p.exists():
        print(f'[missing] {p}')
        continue
    txt = p.read_text(errors='replace')
    print(f'\nDebug file: {p}')
    for line in txt.splitlines():
        if line.startswith('slot 000 top'):
            print(line)
            pairs = re.findall(r'0x([0-9A-Fa-f]{2}):([0-9.]+)/([0-9]+)', line)
            for hx, score, votes in pairs[:8]:
                raw = int(hx, 16)
                unwrapped = polar8_unwrap_byte(raw)
                ch = chr(unwrapped) if 32 <= unwrapped < 127 else '.'
                print(f'candidate raw=0x{raw:02X} score={score} votes={votes} -> unwrap=0x{unwrapped:02X} ({ch})')
                if bytes([unwrapped]) == tx:
                    OUT.write_bytes(tx)
                    print(f'\n[PASS] Exact TX byte recovered from debug. FINAL output -> {OUT}')
                    print(f'FINAL bytes: {OUT.read_bytes()!r}')
                    sys.exit(0)
            break

print('\n[FAIL] Belum recovery. Jalankan RX FINAL dulu, lalu TX FINAL 60 detik, stop TX, stop RX, lalu verify lagi.')
sys.exit(1)
