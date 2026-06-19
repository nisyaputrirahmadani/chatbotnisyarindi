# SmartCampus AI - AI Berbasis Smart System

## Ringkasan
Project ini menambahkan **model AI yang benar-benar berjalan** (training + evaluasi + confusion matrix + grafik) untuk kebutuhan **Prediksi Ketepatan Kelulusan**.

Model dilatih menggunakan dataset sintetik berbasis fitur akademik:
- IPK
- SKS
- Progress Skripsi
- Kehadiran

## Struktur
- `ml/train.py` : training & evaluasi + simpan model
- `ml/datasets/` : dataset CSV
- `ml/models/` : model tersimpan (setelah training)
- `ml/outputs/` : confusion matrix & grafik
- `server.py` : Flask backend untuk prediksi & menampilkan evaluasi
- `aichatbot.html.html` : frontend (memanggil backend)

## Setup
1) Install Python packages:
```bash
pip install -r requirements.txt
```

2) Training model:
```bash
python ml/train.py
```

3) Jalankan server:
```bash
python server.py
```

4) Buka UI:
- `http://127.0.0.1:5000/`

## Catatan
Grafik & Confusion Matrix akan berada di `ml/outputs/` dan ditampilkan pada UI.

