# TA-11: SteamPulse SVM — Analisis Sentimen Ulasan Game Steam

- **Nama:** Sigit Miraj Permana
- **NIM:** 301240037
- **Kelas:** 5B — Teknik Informatika, Universitas Bale Bandung (UNIBBA)
- **Dataset Kaggle:** [Steam Reviews (`andrewmvd/steam-reviews`)](https://www.kaggle.com/datasets/andrewmvd/steam-reviews)
- **Algoritma:** Support Vector Machine (Linear vs RBF Kernel) + TF-IDF Vectorizer

## Struktur Folder
- `app.py` — Flask server (siap deploy di Vercel)
- `vercel.json` — Konfigurasi Vercel Serverless Python
- `requirements.txt` — Dependensi ringan (tanpa library berat agar di bawah 500 MB)
- `data/steam_reviews_sample.csv` — Sampel dataset ulasan Steam
- `models/svm_steam_pipeline.joblib` — Pipeline TF-IDF + SVM terlatih
- `models/metrics.json` — Hasil evaluasi model
- `static/images/` — Grafik evaluasi & kata kunci dominan (tema light/putih bersih)
- `templates/index.html` — Antarmuka Aesthetic Light dengan aksen biru, ungu, rose, dan emerald

## Cara Menjalankan Lokal
```bash
pip install -r requirements.txt
python app.py
```
Buka `http://localhost:5000` di browser.

## Cara Deploy ke Vercel
1. Push folder ini ke repositori GitHub.
2. Import repositori di dashboard Vercel.
3. Vercel otomatis membaca `vercel.json` dan `app.py`.
