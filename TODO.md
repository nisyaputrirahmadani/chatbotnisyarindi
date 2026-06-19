# TODO - PROJECT AI BERBASIS SMART SYSTEM

## Rencana Implementasi
- [ ] Buat folder project ML: `ml/`, `ml/datasets/`, `ml/models/`, `ml/outputs/`
- [ ] Buat dataset untuk prediksi kelulusan/ketepatan waktu (opsi 2): CSV sintetik + script generasi/penjelasan.
- [ ] Implementasi pipeline ML training & evaluasi (`ml/train.py`) memakai model klasifikasi (mis. RandomForest) + hitung metrik + Confusion Matrix.
- [ ] Simpan model terlatih: `ml/models/graduation_timing_model.pkl`.
- [ ] Buat server backend (`server.py`) untuk:
  - [ ] endpoint `/predict` memproses input fitur (IPK, SKS, progress skripsi, kehadiran) dan mengembalikan prediksi + confidence
  - [ ] endpoint `/evaluation` mengembalikan metrik & path/artefak grafis
- [x] Update UI di `aichatbot.html.html`:

  - [ ] Tambahkan form input fitur prediksi (IPK, progress skripsi, kehadiran, SKS, dsb)
  - [ ] Tambahkan tombol "Prediksi dengan AI" yang memanggil backend `/predict`
  - [ ] Tampilkan hasil prediksi dan confidence
  - [ ] Tampilkan Confusion Matrix dan grafik hasil training dari `ml/outputs/`
- [ ] Tambahkan `README.md` berisi cara menjalankan (training + server) dan interpretasi hasil.
- [ ] Validasi: jalankan training, jalankan server, pastikan endpoint bekerja, dan UI menampilkan grafik & confusion matrix.

