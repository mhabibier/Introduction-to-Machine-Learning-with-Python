# Catatan reproduksi

Tugas ini menggunakan judul Tugas 3 sesuai klarifikasi mahasiswa. Judul buku mengikuti repository yang dipilih dan contoh dosen, yaitu Introduction to Machine Learning with Python. Teks instruksi yang menyebut Transformers in Action tidak dipakai untuk menentukan materi.

## Cakupan

Bab 1 mereproduksi alur Iris dengan kNN, audit bentuk data, visualisasi, dan evaluasi. Stratifikasi dan seed 42 merupakan penyesuaian sehingga skor tidak harus sama dengan buku.

Bab 2 mencakup keluarga algoritme utama: kNN klasifikasi/regresi, OLS, Ridge, Lasso, logistic regression, tiga varian Naive Bayes, pohon, random forest, gradient boosting, SVM, MLP, serta skor keputusan dan probabilitas. Diabetes menggantikan contoh regresi Boston. Tidak mereproduksi setiap variasi parameter dan gambar mglearn.

Bab 3 mencakup scaling, PCA, NMF, t-SNE, K-Means, agglomerative, dendrogram, DBSCAN, ARI, silhouette, dan kuantisasi vektor. Digits menggantikan LFW untuk dekomposisi citra. Hasil Digits tidak diklaim mereproduksi eksperimen wajah. Clustering menggunakan data sintetis dan Digits, bukan seluruh analisis wajah buku.

Bab 4 mencakup kategori, ColumnTransformer, binning, polinomial/interaksi, log1p, seleksi univariat, model-based dan RFE. Tabel kategori dan sinusoida merupakan data demonstrasi sendiri. Fitur jam siklis merupakan ilustrasi pengetahuan domain, bukan reproduksi dataset sepeda buku.

Bab 5 mencakup strategi CV, grid search, nested CV, evaluasi biner/multikelas/regresi, ketidakseimbangan, PR dan ROC. GroupKFold dan TimeSeriesSplit memakai indeks kecil untuk memeriksa batas split.

Bab 6 mencakup preprocessing dalam CV, pipeline, akses atribut, pencarian bersama transformasi dan model, serta cache sementara. Data noise digunakan memperlihatkan kebocoran seleksi fitur.

Bab 7 menggunakan 20 Newsgroups empat kategori sebagai adaptasi korpus IMDb. Ini klasifikasi topik, bukan reproduksi skor sentimen IMDb. CountVectorizer, TF-IDF, n-gram, stop words, koefisien, stemming Porter, LDA, NMF dan clustering dijalankan. Lemmatisasi dijelaskan secara teori; spaCy dan WordNet tidak dijalankan. Perubahan ini membatasi keterbandingan dengan contoh buku.

Bab 8 memuat penjelasan penerapan dan contoh estimator MedianCenterer beserta pengujiannya. Tidak ada deployment produksi. Contoh implementasi tambahan ditandai di notebook.

## API dan keterulangan

Seed eksperimen 42; sebagian splitter dan algoritme deterministik tidak membutuhkan seed. `get_feature_names_out` dan `sparse_output` mengikuti API saat ini. Thread dibatasi pada peluncur. Versi paket aktual dicatat dalam manifest; requirements mematok versi yang digunakan. Dataset kecil berasal dari scikit-learn, berita dari pengelola 20 Newsgroups melalui loader resmi scikit-learn.

Notebook resmi penulis dibaca sebagai acuan struktur. Kode dan uraian di sini disusun ulang; sumber buku tetap perlu dibaca untuk penjelasan dan contoh lengkap. Angka pada notebook hanya hasil pembagian dan konfigurasi yang ditampilkan. Tidak ada klaim skor terbaik atau kesamaan angka dengan semua listing asli.
