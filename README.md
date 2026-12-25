# SesiCheck | Demo Streamlit P15

## Windows
1. Ekstrak ZIP ke folder yang dapat ditulis. Pasang Python 3.12 64-bit dengan Python Launcher untuk Windows jika belum tersedia.
2. Klik dua kali Jalankan.bat. Internet diperlukan untuk mengunduh paket pada penggunaan pertama. Lingkungan Python terpisah dibuat di .venv.
3. Tunggu PASS dan buka alamat lokal yang tampil di terminal, biasanya http://127.0.0.1:8501. Biarkan terminal terbuka. Tekan Ctrl+C di terminal untuk berhenti.
4. Sebelum presentasi, jalankan sekali saat terhubung ke internet. Pada penggunaan berikutnya peluncur memakai paket lokal.

## Alternatif melalui terminal Windows di folder hasil ekstraksi
    py -3.12 -m venv .venv
    .venv\Scripts\python.exe -m pip install -r requirements.txt
    .venv\Scripts\python.exe model.py
    .venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1

Untuk macOS/Linux, gunakan python3.12 untuk membuat venv dan .venv/bin/python untuk perintah berikutnya. Jika dependensi rusak, ubah nama folder .venv lalu jalankan ulang peluncur.

## Alur demo maksimal 3 menit
- 0–30 detik. Jelaskan keputusan H-1 pukul 18.00 untuk menentukan prioritas konfirmasi sesi luring. Gunakan data sintetis.
- 30–75 detik. Contoh 1 (FINAL-0001) menghasilkan 12,36%, di bawah ambang 27%. Pantau seperti biasa.
- 75–120 detik. Contoh 2 (FINAL-0002) menghasilkan 34,77%. Minta verifikasi manusia. Bandingkan dua hasil tanpa menganggap satu fitur sebagai penyebab.
- 120–150 detik. Ubah status rapat atau konfirmasi. Untuk angka ketik nilai lalu tekan Enter. Skor diperbarui otomatis. Atur ulang ke contoh 1.
- 150–180 detik. Buka evaluasi. Sebutkan 53 dari 98 gangguan terdeteksi dan 45 terlewat. Biaya simulasi turun 42,35% terhadap Dummy prior. Belum ada validasi lapangan.
Jika aplikasi bermasalah, gunakan notebook demo Colab P15 yang sudah disimpan atau jelaskan dua contoh di atas dari panduan ini.

## Reproduksi
model.py memuat pipeline_final.joblib asli P14 (StandardScaler untuk enam fitur numerik dan tiga fitur biner yang diteruskan ke Logistic Regression). Persentase masukan dikonversi menjadi proporsi. Kolom target, ID dan keluaran arsip tidak digunakan sebagai fitur. Ambang dari keputusan_terkunci.json adalah 0,27, diterapkan sebelum pembulatan. Tidak ada pelatihan ulang atau pemilihan ambang dengan data uji.
Perintah python model.py memeriksa 500 probabilitas (selisih absolut < 1e-12) dan keputusan terhadap prediksi_test_final.csv. PASS menunjukkan reproduksi arsip, bukan akurasi 100%. Gunakan hanya model bawaan dari sumber tepercaya. Jangan memuat berkas joblib asing.

Aplikasi berjalan lokal. Gunakan input rekaan tanpa identitas. Jangan gunakan untuk penilaian dosen atau pembatalan kelas otomatis.
