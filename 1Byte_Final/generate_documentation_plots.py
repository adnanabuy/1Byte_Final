from pathlib import Path
import json, math, csv
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'plots_for_documentation'
OUT.mkdir(exist_ok=True)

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

def byte_to_bits(v):
    return np.array([(v >> (7-i)) & 1 for i in range(8)], dtype=np.uint8)

def polar32_8_bits(v):
    u = np.zeros(32, dtype=np.uint8)
    u[-8:] = byte_to_bits(v)
    return polar_transform(u)

def pad48(bits32):
    pilot_idx = np.arange(0, 48, 3, dtype=np.int32)[:16]
    mask = np.ones(48, dtype=bool)
    mask[pilot_idx] = False
    data_idx = np.nonzero(mask)[0]
    out = np.zeros(48, dtype=np.uint8)
    out[data_idx] = bits32
    state = 0x35
    pilots = []
    for _ in range(len(pilot_idx)):
        fb = ((state >> 5) ^ (state >> 3)) & 1
        state = ((state << 1) & 0x3F) | fb
        pilots.append(0 if (state & 1) == 0 else 1)
    out[pilot_idx] = np.array(pilots, dtype=np.uint8)
    return out

def papr_db(x):
    p = np.abs(x)**2
    return float(10*np.log10((np.max(p)+1e-12)/(np.mean(p)+1e-12)))

def ofdm_symbol_from_48_symbols(sym48, fft_len=64):
    carriers = [-26,-25,-24,-23,-22,-20,-19,-18,-17,-16,-15,-14,-13,-12,-11,-10,-9,-8,-6,-5,-4,-3,-2,-1,1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26]
    freq = np.zeros(fft_len, dtype=np.complex64)
    bins = [c if c >= 0 else fft_len + c for c in carriers]
    freq[bins] = sym48
    return np.fft.ifft(freq)

# Kyber mapping plot
session = json.loads((ROOT/'kyber_ofdm_session_usrp.json').read_text())
perm = np.array(session['perm'], dtype=int)
plt.figure(figsize=(9,4.8))
plt.stem(np.arange(len(perm)), perm)
plt.xlabel('Logical subcarrier index')
plt.ylabel('Physical subcarrier index after Kyber permutation')
plt.title('Kyber/OQS Subcarrier Scrambling Map')
plt.grid(True, alpha=0.35)
plt.tight_layout()
plt.savefig(OUT/'kyber_subcarrier_mapping_plot.png', dpi=180)
plt.close()

# PAPR CCDF and bar, deterministic byte sweep
papr_uncoded = []
papr_polar = []
rng = np.random.default_rng(1234)
for _ in range(1024):
    v = int(rng.integers(0, 256))
    # baseline uncoded: repeat raw 8 bits to 48 BPSK carriers
    raw_bits = np.resize(byte_to_bits(v), 48)
    raw_sym = (1.0 - 2.0*raw_bits).astype(np.complex64)
    papr_uncoded.append(papr_db(ofdm_symbol_from_48_symbols(raw_sym)))
    pol_bits = pad48(polar32_8_bits(v))
    pol_sym = (1.0 - 2.0*pol_bits).astype(np.complex64)
    papr_polar.append(papr_db(ofdm_symbol_from_48_symbols(pol_sym)))

papr_uncoded = np.array(papr_uncoded)
papr_polar = np.array(papr_polar)
plt.figure(figsize=(6.5,4.2))
plt.bar(['Uncoded OFDM', 'Polar-coded OFDM'], [papr_uncoded.mean(), papr_polar.mean()])
plt.ylabel('Mean PAPR (dB)')
plt.title('Mean PAPR Comparison')
plt.grid(True, axis='y', alpha=0.35)
plt.tight_layout()
plt.savefig(OUT/'papr_mean_bar_plot.png', dpi=180)
plt.close()

plt.figure(figsize=(6.5,4.2))
for arr, label in [(papr_uncoded, 'Uncoded OFDM'), (papr_polar, 'Polar-coded OFDM')]:
    xs = np.sort(arr)
    ccdf = 1.0 - np.arange(1, len(xs)+1)/len(xs)
    plt.semilogy(xs, ccdf, label=label)
plt.xlabel('PAPR (dB)')
plt.ylabel('CCDF = P(PAPR > x)')
plt.title('PAPR CCDF')
plt.grid(True, which='both', alpha=0.35)
plt.legend()
plt.tight_layout()
plt.savefig(OUT/'papr_ccdf_plot.png', dpi=180)
plt.close()

# simple block diagram as a saved figure
fig, ax = plt.subplots(figsize=(13,2.6))
ax.axis('off')
blocks = ['Input .txt','Byte/bit','Polar code','BPSK','Kyber subcarrier\nscrambling','OFDM IFFT + CP','USRP TX/RX','Kyber inverse','Polar/BPSK\ndecode','Output .txt']
xpos = np.linspace(0.04, 0.96, len(blocks))
for i, (x, label) in enumerate(zip(xpos, blocks)):
    ax.text(x, 0.55, label, ha='center', va='center', fontsize=9, bbox=dict(boxstyle='round,pad=0.35', fc='white', ec='black'))
    if i < len(blocks)-1:
        ax.annotate('', xy=(xpos[i+1]-0.045, 0.55), xytext=(x+0.045,0.55), arrowprops=dict(arrowstyle='->'))
ax.set_title('End-to-End OFDM Subcarrier Scrambling System')
plt.tight_layout()
plt.savefig(OUT/'system_flow_block_diagram.png', dpi=180)
plt.close()
print('Generated documentation plots in', OUT)
