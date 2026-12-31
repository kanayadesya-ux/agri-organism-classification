# 🌱 AgriScan – Agricultural Organism Classification

**Implementasi dan Perbandingan Model Convolutional Neural Network (CNN) dan MobileNetV2 untuk Klasifikasi Organisme pada Bidang Pertanian Berbasis Citra Digital**

## Deskripsi Proyek

AgriScan merupakan aplikasi klasifikasi organisme pertanian berbasis citra digital yang memanfaatkan teknologi Deep Learning. Aplikasi ini dikembangkan untuk mengidentifikasi organisme melalui gambar yang diunggah oleh pengguna.

Proyek ini mengimplementasikan dan membandingkan dua arsitektur Deep Learning, yaitu Convolutional Neural Network (CNN) dan MobileNetV2. Kedua model menghasilkan prediksi beserta persentase confidence sehingga pengguna dapat melihat perbandingan hasil klasifikasi.

## Tujuan

- Mengembangkan aplikasi klasifikasi organisme pertanian berbasis citra digital.
- Mengimplementasikan model CNN dan MobileNetV2.
- Membandingkan performa kedua model berdasarkan hasil evaluasi.
- Mengintegrasikan model ke dalam aplikasi web menggunakan Flask.

## Dataset

Dataset yang digunakan adalah **Agricultural Pests Image Dataset** dari Kaggle.

Sumber dataset:  
https://www.kaggle.com/datasets/vencerlanz09/agricultural-pests-image-dataset

Dataset terdiri dari 5.494 gambar dengan 12 kelas organisme:

1. Ants
2. Bees
3. Beetle
4. Catterpillar
5. Earthworms
6. Earwig
7. Grasshopper
8. Moth
9. Slug
10. Snail
11. Wasp
12. Weevil

### Pembagian Dataset

| Data | Jumlah Gambar |
|---|---:|
| Training | 3.845 |
| Validation | 824 |
| Testing | 825 |
| **Total** | **5.494** |

Pembagian dataset dilakukan menggunakan metode stratified splitting agar proporsi kelas tetap terjaga pada setiap subset.

## Preprocessing

Tahapan preprocessing yang dilakukan meliputi:

- Pemeriksaan gambar dan validasi file.
- Mengubah ukuran gambar menjadi 224 × 224 piksel.
- Menggunakan format warna RGB.
- Normalisasi nilai piksel untuk model CNN.
- Menggunakan preprocessing khusus MobileNetV2.
- Membagi dataset menjadi training, validation, dan testing.

## Model Deep Learning

### 1. Convolutional Neural Network (CNN)

CNN digunakan untuk mempelajari fitur visual dari gambar organisme melalui beberapa lapisan konvolusi dan pooling.

Model CNN yang digunakan pada aplikasi adalah CNN Improved.

### 2. MobileNetV2

MobileNetV2 merupakan arsitektur Deep Learning yang menggunakan pendekatan lightweight sehingga lebih efisien dalam pemrosesan citra.

Model yang digunakan adalah MobileNetV2 Fine-Tuning V2.

## Hasil Evaluasi Model

Berikut hasil evaluasi model pada data testing:

| Model | Test Accuracy | Test Loss | Weighted F1-Score |
|---|---:|---:|---:|
| CNN Improved | 43,15% | 1,7063 | 40,70% |
| MobileNetV2 Fine-Tuning V2 | 88,12% | 0,4024 | 88,14% |

Berdasarkan hasil evaluasi, MobileNetV2 Fine-Tuning V2 memperoleh performa lebih tinggi dibandingkan CNN Improved pada eksperimen ini.

## Teknologi yang Digunakan

- Python
- TensorFlow
- Keras
- NumPy
- Pandas
- Scikit-learn
- Matplotlib
- Pillow
- Flask
- HTML
- CSS
- JavaScript
- Git dan GitHub
- Railway

## Menjalankan Aplikasi Secara Lokal

### 1. Clone Repository

```bash
git clone https://github.com/kanayadesya-ux/agri-organism-classification.git
```

### 2. Masuk ke Folder Proyek

```bash
cd agri-organism-classification
```

### 3. Buat Virtual Environment

```bash
python -m venv .venv
```

### 4. Aktifkan Virtual Environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Instal Dependencies

```bash
pip install -r requirements.txt
```

### 6. Jalankan Aplikasi

```bash
python app.py
```

Buka browser dan akses:

```text
http://127.0.0.1:5000
```

## Deployment

Aplikasi AgriScan telah di-deploy menggunakan Railway.

**Website:**  
https://agri-organism.up.railway.app

## Struktur Proyek

```text
agri-organism-classification/
│
├── models/
│   ├── best_cnn.keras
│   └── mobilenetv2_finetuned_v2.keras
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   └── agriculturalUAP.ipynb
│
├── results/
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── images/
│   │   └── organisms/
│   ├── js/
│   │   └── script.js
│   └── uploads/
│
├── templates/
│   └── index.html
│
├── app.py
├── class_names.json
├── requirements.txt
└── README.md
```

## Author

**Kanaya Desya Putri Wijaya - 202510370110165**
