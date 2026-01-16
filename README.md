📊 Prediksi Performa Mahasiswa Menggunakan Machine Learning (Prediksi Nilai Akhir Mahasiswa)

Nama : Annisa Marwa Shafa
NPM : 2441031
Program Studi : Sistem Informasi
Mata Kuliah : Machine Learning
Jenis Tugas : Ujian Akhir Semester (UAS)

# Deskripsi Proyek
Proyek ini merupakan tugas Ujian Akhir Semester (UAS) pada mata kuliah Machine Learning.
Proyek ini bertujuan untuk membangun sebuah sistem prediksi performa akademik mahasiswa menggunakan metode Machine Learning berbasis regresi.

Model Machine Learning dilatih menggunakan dataset performa mahasiswa, kemudian disimpan dan diintegrasikan ke dalam aplikasi berbasis FastAPI.
Aplikasi ini memungkinkan pengguna untuk melakukan prediksi nilai akhir mahasiswa melalui antarmuka web sederhana dengan memasukkan beberapa parameter akademik.

# Tujuan Proyek
Tujuan dari pengembangan proyek ini adalah:

> Menerapkan konsep Machine Learning pada permasalahan akademik
> Melatih model regresi untuk memprediksi nilai akhir mahasiswa
>Mengintegrasikan model Machine Learning ke dalam aplikasi berbasis web
>Memahami alur kerja Machine Learning mulai dari pengolahan data, pelatihan model, hingga deployment sederhana

# Dataset
Dataset yang digunakan dalam proyek ini adalah Student Performance Dataset yang disimpan dalam format CSV.

Dataset berisi data performa mahasiswa dengan beberapa atribut yang berhubungan dengan proses belajar dan hasil akademik.

Nama file dataset:
> student_data.csv
Dataset ini digunakan sebagai data latih untuk memprediksi nilai akhir mahasiswa.

# Algoritma yang Digunakan
Algoritma Machine Learning yang digunakan dalam proyek ini adalah Regresi Linier (Linear Regression).
Regresi Linier dipilih karena:
> Cocok untuk memprediksi nilai numerik kontinu seperti nilai akademik
> Mudah diimplementasikan dan dipahami
> Memiliki interpretasi hasil yang sederhana
Sesuai untuk kebutuhan pembelajaran pada mata kuliah Machine Learning

# Variabel Independen dan Dependen
Variabel Independen (X)
Variabel input yang digunakan untuk memprediksi nilai akhir mahasiswa, yaitu:
- study_hours → jumlah jam belajar mahasiswa
- attendance → persentase kehadiran mahasiswa
- previous_score → nilai akademik sebelumnya

Variabel Dependen (Y)
Variabel target yang diprediksi oleh model, yaitu:
- final_score → nilai akhir mahasiswa

# Metode dan Teknologi
Proyek ini menggunakan metode dan teknologi sebagai berikut:
- Metode Machine Learning : Regresi
- Bahasa Pemrograman : Python
- Framework API : FastAPI
- Library Pendukung:
   pandas
   numpy
   scikit-learn
   fastapi
   uvicorn
   python-multipart

# Struktur Folder Proyek
student-performance-web-app/
├── train.py                         # Script pelatihan model Machine Learning
├── main.py                          # Aplikasi FastAPI
├── student_performance_model.pkl    # Model hasil training
├── index.html                       # Antarmuka web
├── student_data.csv                 # Dataset performa mahasiswa
├── requirements.txt                 # Daftar library
├── .venv/                           # Virtual environment
└── README.md                        # Dokumentasi proyek

# Cara Menjalankan Proyek
1. Membuat Virtual Environment
python -m venv .venv

2. Mengaktifkan Virtual Environment
.venv\Scripts\activate

3. Menginstal Library
pip install -r requirements.txt

4. Melatih Model
python train.py

Setelah proses training selesai, model akan tersimpan dalam file:

> student_performance_model.pkl

5. Menjalankan Aplikasi FastAPI
uvicorn main:app --reload

6. Membuka Aplikasi
Buka browser dan akses:

> http://127.0.0.1:8000

# Implementasi Sistem
Model Machine Learning yang telah dilatih disimpan dalam format .pkl dan digunakan kembali oleh aplikasi FastAPI.
Pengguna dapat memasukkan data seperti jam belajar, tingkat kehadiran, dan nilai sebelumnya melalui antarmuka web untuk mendapatkan prediksi nilai akhir mahasiswa secara langsung.

# Kesimpulan
Proyek ini berhasil menerapkan konsep Machine Learning dalam memprediksi performa akademik mahasiswa serta mengintegrasikannya ke dalam aplikasi berbasis web menggunakan FastAPI.
Melalui proyek ini, mahasiswa dapat memahami alur lengkap pengembangan sistem Machine Learning mulai dari pengolahan data, pelatihan model, hingga deployment sederhana.

# untuk mengaktifkan .venv
.venv\Scripts\activate
atau
.\.venv\Scripts\Activate.ps1

# untuk mengaktifkan uvicorn
uvicorn main:app --reload