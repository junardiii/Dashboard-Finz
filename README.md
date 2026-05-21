# 💰 FinZ Financial Analytics Dashboard

## 📌 Deskripsi Proyek

FinZ Financial Analytics Dashboard merupakan proyek analisis data keuangan yang dirancang untuk membantu pengguna memahami pola transaksi, memantau kondisi keuangan, memprediksi saldo akhir bulan, serta mendeteksi potensi over-spending berdasarkan histori transaksi.

Proyek ini memanfaatkan teknik analisis data, visualisasi interaktif, dan machine learning untuk menghasilkan insight yang dapat membantu pengguna dalam mengelola keuangan pribadi secara lebih efektif.

Dashboard dikembangkan menggunakan Streamlit sehingga hasil analisis dapat diakses secara interaktif dan mudah dipahami.

---

## 🎯 Latar Belakang

Pengelolaan keuangan pribadi menjadi salah satu tantangan yang sering dihadapi oleh generasi muda. Tingginya frekuensi transaksi harian dan beragam kategori pengeluaran membuat pengguna kesulitan dalam memantau kondisi keuangan secara menyeluruh.

Melalui proyek ini, dilakukan analisis terhadap data transaksi pengguna untuk:

- Mengidentifikasi pola pengeluaran pengguna.
- Mengetahui kategori pengeluaran yang paling memengaruhi saldo.
- Memprediksi saldo akhir bulan menggunakan machine learning.
- Mendeteksi transaksi yang berpotensi menyebabkan over-spending.
- Menyajikan hasil analisis dalam dashboard interaktif.

---

## ❓ Business Questions

Proyek ini dikembangkan untuk menjawab beberapa pertanyaan bisnis berikut:

1. Bagaimana pola dan kategori pengeluaran memengaruhi saldo akhir bulan pengguna?
2. Seberapa akurat model machine learning dalam memprediksi saldo akhir bulan berdasarkan histori transaksi pengguna?
3. Feature transaksi apa yang paling berpengaruh terhadap hasil prediksi saldo akhir bulan?
4. Bagaimana perilaku transaksi harian dapat digunakan untuk mendeteksi potensi over-spending sebelum akhir bulan?

---

## 📂 Dataset

Dataset yang digunakan berisi data transaksi keuangan pengguna yang telah melalui proses pembersihan dan validasi.

### Informasi Dataset

- Jumlah transaksi: ± 2.500 transaksi
- Jumlah pengguna: ± 120 pengguna
- Format data: CSV dan XLSX

### Struktur Data

| Kolom | Deskripsi |
|---------|---------|
| id_pengguna | Identitas unik pengguna |
| timestamp | Waktu transaksi |
| deskripsi_transaksi | Keterangan transaksi |
| kategori | Kategori transaksi |
| tingkat_kepentingan | Tingkat prioritas transaksi |
| jumlah_pengeluaran | Nominal pengeluaran |
| uang_masuk_deposit | Nominal pemasukan/deposit |
| saldo_bank | Saldo pengguna setelah transaksi |

---

## 🛠️ Tech Stack

Proyek ini dikembangkan menggunakan teknologi berikut:

### Programming Language

- Python

### Data Processing

- Pandas
- NumPy

### Data Visualization

- Matplotlib
- Seaborn

### Machine Learning

- Scikit-Learn
- Random Forest Regressor

### Dashboard Development

- Streamlit

### Model Persistence

- Joblib

---

## 🔄 Project Workflow

### 1. Business Understanding

Pada tahap ini dilakukan identifikasi permasalahan dan perumusan pertanyaan bisnis yang dapat dijawab menggunakan data.

### 2. Data Wrangling

Tahapan yang dilakukan meliputi:

- Data Gathering
- Data Assessing
- Data Cleaning

Tujuannya adalah memastikan kualitas data sebelum dilakukan analisis lebih lanjut.

### 3. Exploratory Data Analysis (EDA)

Analisis dilakukan untuk memahami karakteristik data dan menemukan pola yang relevan.

Analisis yang dilakukan:

- Distribusi kategori transaksi
- Total pengeluaran per kategori
- Tren pengeluaran harian
- Distribusi saldo pengguna
- Deteksi over-spending menggunakan metode IQR

### 4. Feature Engineering

Persiapan data untuk machine learning dilakukan melalui:

- Encoding kategori
- Pemilihan feature
- Pembuatan dataset training dan testing

### 5. Machine Learning

Model yang digunakan:

**Random Forest Regressor**

Target prediksi:

- saldo_bank

### 6. Model Evaluation

Evaluasi model dilakukan menggunakan:

- MAE (Mean Absolute Error)
- RMSE (Root Mean Squared Error)
- R² Score

### 7. Dashboard Development

Hasil analisis dan model machine learning ditampilkan melalui dashboard interaktif menggunakan Streamlit.

---

## 📊 Dashboard Features

Dashboard menyediakan beberapa fitur utama:

### Ringkasan Dataset

Menampilkan:

- Jumlah transaksi
- Jumlah pengguna
- Total pengeluaran
- Total deposit

### Analisis Pengeluaran per Kategori

Visualisasi total pengeluaran berdasarkan kategori transaksi.

### Tren Pengeluaran Harian

Menampilkan pola pengeluaran pengguna dari waktu ke waktu.

### Deteksi Over-Spending

Mengidentifikasi transaksi yang berada di luar rentang normal menggunakan metode IQR.

### Evaluasi Model Machine Learning

Menampilkan:

- MAE
- RMSE
- R² Score

### Actual vs Predicted Balance

Visualisasi perbandingan antara saldo aktual dan saldo hasil prediksi model.

### Feature Importance

Menampilkan feature yang paling berpengaruh terhadap hasil prediksi saldo.

### Dataset Preview

Menampilkan sampel data transaksi yang digunakan dalam analisis.

---

## 📁 Struktur Repository

```text
DATA/
│
├── dashboard/
│   └── app.py
│
├── data/
│   ├── data_dictionary.md
│   ├── dataset_finz.csv
│   └── dataset_finz.xlsx
│
├── models/
│   ├── evaluasi_model.csv
│   ├── feature_importance.csv
│   ├── hasil_prediksi.csv
│   └── random_forest_saldo.pkl
│
├── notebooks/
│   └── eda.ipynb
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## 🚀 Cara Menjalankan Project

### 1. Clone Repository

```bash
git clone https://github.com/USERNAME/finz-financial-analytics-dashboard.git
```

### 2. Masuk ke Folder Project

```bash
cd finz-financial-analytics-dashboard
```

### 3. Install Dependency

```bash
pip install -r requirements.txt
```

### 4. Menjalankan Dashboard

```bash
streamlit run dashboard/app.py
```

Dashboard akan berjalan pada browser lokal.

---

## 📈 Insight Utama

Berdasarkan hasil analisis yang dilakukan:

- Kategori pengeluaran tertentu memberikan kontribusi terbesar terhadap berkurangnya saldo pengguna.
- Pola transaksi harian dapat digunakan sebagai indikator awal potensi over-spending.
- Machine learning dapat digunakan untuk memprediksi saldo akhir bulan berdasarkan histori transaksi pengguna.
- Beberapa feature memiliki pengaruh yang lebih besar dibandingkan feature lainnya terhadap hasil prediksi saldo.
- Dashboard interaktif mempermudah pengguna dalam memahami kondisi keuangan dan perilaku transaksi mereka.

---

## 📚 Dokumentasi Tambahan

Dokumen pendukung yang tersedia dalam repository:

- Data Dictionary
- Notebook EDA
- Model Machine Learning
- Dashboard Streamlit
- Dataset CSV dan XLSX

---

## 🏆 Capstone Project

Repository ini dikembangkan sebagai bagian dari proyek capstone untuk menerapkan proses Data Science secara end-to-end, mulai dari Business Understanding, Data Wrangling, Exploratory Data Analysis (EDA), Machine Learning, hingga Dashboard Development menggunakan Streamlit.