GRAFIK TAMBAHAN PADA GUI FINAL

TX GUI:
1. KYBER Proof: TX Original vs Scrambled Subcarriers
   Menunjukkan carrier logis sebelum scrambling dan carrier fisik setelah Kyber/OQS permutation.
2. TX BPSK Symbol Levels before Kyber Scrambling
   Menunjukkan level simbol BPSK sebelum diacak. Real part idealnya berada di +1 dan -1.
3. TX PAPR Monitor after Polar-coded OFDM
   Menampilkan indikator PAPR per simbol OFDM setelah Polar-coded OFDM, IFFT, dan cyclic prefix.
4. TX Real OFDM Waveform to USRP
   Menunjukkan sinyal domain waktu yang dikirim ke USRP.
5. TX Real OFDM Spectrum to USRP
   Menunjukkan spektrum sinyal OFDM yang dikirim.

RX GUI:
1. RX Restored Subcarriers after Frame Sync + Kyber Inverse
   Menunjukkan subcarrier setelah inverse permutation Kyber pada sisi penerima.
2. RX BPSK Symbol Levels after Equalization + Kyber Inverse
   Menunjukkan level simbol BPSK setelah equalization dan Kyber inverse.
3. RX Real OFDM Time-Domain Waveform from USRP
   Menunjukkan sinyal domain waktu hasil penerimaan USRP.
4. RX Real OFDM Spectrum from USRP
   Menunjukkan spektrum sinyal yang diterima.

Catatan: grafik BPSK ditampilkan sebagai I/Q time sink agar kompatibel dengan GNU Radio 3.10 dan tidak mengubah rantai utama TX/RX. Output validasi tetap menggunakan verifier: verify_and_extract_exact_FINAL_NO_NUMPY.py.
