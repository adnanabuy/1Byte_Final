CAPSTONE FINAL STABLE - 1 BYTE SEQUENTIAL MODE
Topik: Pengacakan Subcarrier OFDM Berbasis CRYSTALS-Kyber/ML-KEM dengan BPSK dan Polar Code

STATUS PENGUJIAN:
- Versi ini adalah versi final stabil untuk demo wireless 1 byte.
- Payload uji yang sudah terbukti PASS adalah file .txt berisi karakter: K
- Output final yang digunakan untuk pembuktian: payload_rx_output_FINAL_CLEAN.txt
- Jika RX mentah berisi KKK atau K berulang, itu normal karena TX mengirim payload berulang. Verifier mengambil 1 byte sesuai panjang input.

FILE UTAMA YANG DIPAKAI:
1. TX Ubuntu:
   tx_usrp_capstone_FINAL_STABLE_1BYTE_BPSK_POLAR_KYBER.grc

2. RX Windows:
   rx_usrp_capstone_FINAL_STABLE_1BYTE_BPSK_POLAR_KYBER.grc

3. File input TX:
   payload_samples/sample_text_payload_v62_1byte.txt
   payload_samples/capstone_input.txt

4. Session Kyber/permutasi:
   kyber_ofdm_session_usrp.json
   v32_kyber_permutation_mapping.csv
   V32_KYBER_PERMUTATION_PROOF.txt

5. Script bantu:
   set_payload_1byte_FINAL.py
   clean_outputs_before_FINAL_run.py
   verify_and_extract_exact_FINAL_NO_NUMPY.py

CARA RUN UNTUK DEMO K:

A. Di Windows RX:
   python3 .\set_payload_1byte_FINAL.py "K"
   python3 .\clean_outputs_before_FINAL_run.py

B. Di Ubuntu TX:
   python3 set_payload_1byte_FINAL.py "K"

C. Urutan GNU Radio:
   1. Jalankan RX lebih dulu di Windows.
   2. Jalankan TX di Ubuntu.
   3. Tunggu sekitar 60 detik.
   4. Stop TX terlebih dahulu.
   5. Stop RX.
   6. Di Windows jalankan verifier:
      python3 .\verify_and_extract_exact_FINAL_NO_NUMPY.py

TARGET OUTPUT:
   [PASS] Exact TX byte found.
   FINAL bytes: b'K'

FILE HASIL FINAL:
   payload_rx_output_FINAL_CLEAN.txt

CATATAN:
- Versi ini difokuskan untuk pembuktian sistem wireless minimum yang stabil.
- Untuk deadline, gunakan demonstrasi input .txt berisi K dan output .txt berisi K.
- Versi multibyte/word mode belum stabil pada kanal wireless, sehingga tidak dimasukkan ke paket final ini.
