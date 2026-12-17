# Introduction to Machine Learning with Python

Tugas 3 individu. Reproduksi teradaptasi kode dan pembahasan teori buku Andreas C. Müller dan Sarah Guido.

Nama: Muhammad Habibie Rabbani  
NIM: 101032300005

## Isi repository

Setiap notebook memuat tujuan, teori sebelum kode, hasil eksekusi, pembacaan hasil, dan ringkasan. Penjelasan ditulis ulang dalam bahasa Indonesia. Kode mengikuti konsep dan alur buku dengan adaptasi dataset dan API yang dijelaskan dalam [catatan reproduksi](CATATAN_REPRODUKSI.md). Repository ini mencakup delapan bab, bukan salinan seluruh listing atau seluruh gambar buku.

### [01. Pengantar Machine Learning](01_pengantar.ipynb)

Tujuan bab ini adalah mengenali alur pembelajaran mesin dan membangun klasifikasi spesies Iris dari pengukuran bunga. Targetnya adalah spesies, sedangkan fitur adalah panjang dan lebar sepal serta petal.

### [02. Supervised Learning](02_supervised_learning.ipynb)

Bab ini membandingkan algoritme klasifikasi dan regresi serta hubungan kapasitas model dengan generalisasi. Eksperimen memakai Breast Cancer Wisconsin, Diabetes, dan data sintetis bawaan scikit-learn.

### [03. Unsupervised Learning dan Preprocessing](03_unsupervised_learning.ipynb)

Bab ini membahas transformasi tanpa target, reduksi dimensi, serta pengelompokan. Digits menggantikan contoh wajah LFW untuk demonstrasi dekomposisi citra yang dapat dijalankan tanpa unduhan wajah.

### [04. Representasi Data dan Rekayasa Fitur](04_representasi_dan_fitur.ipynb)

Representasi menentukan pola yang mudah dipelajari estimator. Bab ini menguji encoding kategori, binning, interaksi, transformasi nonlinier, dan seleksi fitur.

### [05. Evaluasi dan Perbaikan Model](05_evaluasi_model.ipynb)

Bab ini memisahkan pemilihan model dari pengukuran kemampuan generalisasi. Fokusnya rancangan cross-validation, pencarian parameter, dan metrik sesuai tujuan.

### [06. Rantai Algoritme dan Pipeline](06_pipeline.ipynb)

Pipeline menggabungkan preprocessing dan estimator menjadi satu objek. Bab ini menunjukkan penyebab kebocoran preprocessing dan cara mencari parameter seluruh alur dengan aman.

### [07. Bekerja dengan Data Teks](07_data_teks.ipynb)

Bab ini mereproduksi alur representasi teks, klasifikasi, dan topik. Eksperimen menggunakan korpus berita 20 Newsgroups, bukan IMDb; perbedaan domain dan dataset dinyatakan agar skor tidak diklaim sama dengan buku.

### [08. Penutup dan Penerapan](08_penutup.ipynb)

Bab penutup menghubungkan eksperimen notebook dengan sistem yang digunakan. Fokusnya perumusan masalah, pengujian, estimator sendiri, dan arah pengembangan berikutnya.

## Menjalankan

Gunakan Python 3.13 dan jalankan perintah berikut dari root repository.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe jalankan_semua.py
```

Versi lengkap dependensi tersedia pada `requirements-lock.txt`.

Untuk membuka satu bab di VS Code, pilih kernel dari `.venv`, lalu gunakan Run All. Bab 7 membutuhkan koneksi internet pada run pertama untuk mengunduh 20 Newsgroups ke `data/`. Run berikutnya menggunakan cache. Tidak ada data UTS yang digunakan.

Keluaran berada langsung di notebook. `hasil_eksekusi.json` mencatat versi, waktu, jumlah cell, dan hash notebook hasil run terakhir. Peluncur berhenti jika ada cell gagal. Manifest hanya menyatakan eksekusi berhasil, bukan bahwa seluruh teori telah divalidasi dosen.

## Sumber dan penggunaan AI

Buku: Andreas C. Müller dan Sarah Guido, Introduction to Machine Learning with Python, O'Reilly, 2016.

Kode acuan: https://github.com/amueller/introduction_to_ml_with_python pada commit ea60cf6cf791553b6cca7cf31802c68cb3798ebb. Repo contoh dosen digunakan untuk memahami format pengumpulan, bukan menyalin tugas mahasiswa.

Codex membantu menyusun kode adaptasi, penjelasan teori, dan pemeriksaan eksekusi. Pemeriksaan otomatis meliputi eksekusi semua cell, assertion yang relevan, dan pemeriksaan keluaran. Pemilik tugas perlu membaca notebook, memeriksa penjelasan terhadap buku, dan mampu menjelaskan keputusan serta keterbatasannya saat presentasi. Tidak ada klaim bahwa review pribadi tersebut sudah dilakukan.
