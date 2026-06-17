PAPR COMPARISON GUI - FINAL STABLE VERSION

File TX yang sudah diubah:
  tx_usrp_capstone_FINAL_STABLE_1BYTE_BPSK_POLAR_KYBER.grc

File RX tidak diubah jalur utamanya:
  rx_usrp_capstone_FINAL_STABLE_1BYTE_BPSK_POLAR_KYBER.grc

Perubahan utama pada GUI TX:
  - Grafik PAPR sekarang punya 2 garis:
      1) Polar-coded OFDM PAPR = nilai PAPR dari jalur TX live yang masuk ke USRP.
      2) Uncoded OFDM PAPR reference = nilai PAPR referensi tanpa Polar Code.

Catatan penting:
  - Jalur yang masuk ke USRP tetap jalur stabil: TXT -> Polar -> BPSK -> Kyber scrambling -> OFDM -> USRP.
  - Jalur uncoded hanya untuk monitoring/perbandingan PAPR, tidak disambungkan ke USRP.
  - Karena payload final adalah 1 byte K yang di-repeat, kedua garis PAPR bisa terlihat cukup datar. Itu normal.
  - Untuk bukti formal di laporan, tetap gunakan plot dokumentasi: plots_for_documentation/papr_mean_bar_plot.png dan papr_ccdf_plot.png.

Cara pakai:
  1. Di Windows RX: set_payload_1byte_FINAL.py "K" lalu clean_outputs_before_FINAL_run.py.
  2. Di Ubuntu TX: set_payload_1byte_FINAL.py "K".
  3. Buka TX GRC ini, tekan Generate/F5, lalu Run.
  4. Di GUI TX, lihat grafik: TX PAPR Comparison: Uncoded OFDM vs Polar-coded OFDM.
