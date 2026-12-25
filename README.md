# Agricultural Organism Classification

## Implementasi dan Perbandingan Model Convolutional Neural Network (CNN) dan MobileNetV2 untuk Klasifikasi Organisme pada Bidang Pertanian Berbasis Citra Digital

## 1. Deskripsi Proyek

Project ini bertujuan untuk mengembangkan aplikasi Artificial Intelligence berbasis web yang dapat melakukan klasifikasi organisme pada bidang pertanian berdasarkan citra digital.

Penelitian ini menggunakan dataset **Agricultural Pests Image Dataset** yang diperoleh dari Kaggle. Model Deep Learning yang digunakan adalah **Convolutional Neural Network (CNN)** dan **MobileNetV2**.

Kedua model akan dilatih dan dievaluasi untuk mengetahui perbedaan performanya dalam melakukan klasifikasi gambar. Model yang telah dikembangkan selanjutnya akan diintegrasikan ke dalam aplikasi berbasis web sehingga pengguna dapat mengunggah gambar dan memperoleh hasil prediksi kelas organisme.

### Tujuan Proyek

1. Mengembangkan sistem klasifikasi gambar organisme pada bidang pertanian.
2. Mengimplementasikan model Deep Learning menggunakan CNN.
3. Mengimplementasikan model Deep Learning menggunakan MobileNetV2.
4. Membandingkan performa kedua model berdasarkan hasil evaluasi.
5. Mengembangkan aplikasi AI berbasis web untuk melakukan klasifikasi gambar organisme.

## 2. Dataset

Dataset yang digunakan dalam project ini adalah **Agricultural Pests Image Dataset** yang diperoleh dari Kaggle.

### Informasi Dataset

- **Nama Dataset:** Agricultural Pests Image Dataset
- **Sumber:** Kaggle
- **Link Dataset:** https://www.kaggle.com/datasets/vencerlanz09/agricultural-pests-image-dataset
- **Jenis Data:** Image Classification
- **Jumlah Gambar:** 5.494 gambar
- **Jumlah Kelas:** 12 kelas

### Daftar Kelas

Dataset terdiri dari 12 kelas organisme, yaitu:

1. Ants
2. Bees
3. Beetle
4. Caterpillar
5. Earthworms
6. Earwig
7. Grasshopper
8. Moth
9. Slug
10. Snail
11. Wasp
12. Weevil

Jumlah gambar dan kelas diperiksa berdasarkan folder dataset yang telah diunduh dan diekstrak.

## 3. Deskripsi Model

Dalam project ini digunakan dua model Deep Learning untuk melakukan klasifikasi gambar dan membandingkan performanya.

### A. Convolutional Neural Network (CNN)

Convolutional Neural Network (CNN) merupakan arsitektur Deep Learning yang digunakan untuk mengolah data berbentuk gambar.

CNN mempelajari fitur gambar melalui beberapa tahapan, seperti convolution, activation function, pooling, dan proses klasifikasi menggunakan fully connected layer.

Model CNN akan dikembangkan dan dilatih menggunakan dataset yang telah melalui tahap preprocessing.

### B. MobileNetV2

MobileNetV2 merupakan arsitektur Deep Learning yang dirancang agar efisien dalam pemrosesan gambar dengan penggunaan komputasi yang lebih ringan.

Model ini akan digunakan sebagai pembanding terhadap CNN untuk mengetahui perbedaan performa dalam melakukan klasifikasi organisme pada bidang pertanian.

### Perbandingan Model

Kedua model akan dibandingkan berdasarkan hasil evaluasi pada data testing untuk mengetahui model yang memberikan performa terbaik.

## 4. Langkah-langkah Instalasi

Petunjuk instalasi dan menjalankan aplikasi akan dilengkapi setelah proses pengembangan program selesai.

Secara umum, tahapan instalasi meliputi:

1. Mengunduh atau melakukan clone repository GitHub.
2. Menginstal library dan dependensi yang dibutuhkan.
3. Menyiapkan model hasil training.
4. Menjalankan aplikasi berbasis web.

### Clone Repository

```bash
git clone https://github.com/kanayadesya-ux/agri-organism-classification.git
```

Masuk ke direktori project:

```bash
cd agri-organism-classification
```

## 5. Hasil dan Analisis

Evaluasi dilakukan untuk mengetahui kemampuan model CNN dan MobileNetV2 dalam mengklasifikasikan gambar organisme.

Metrik evaluasi yang digunakan meliputi:

- **Accuracy:** Mengukur persentase prediksi yang benar.
- **Precision:** Mengukur ketepatan prediksi pada setiap kelas.
- **Recall:** Mengukur kemampuan model dalam mengenali data dari setiap kelas.
- **F1-Score:** Mengukur keseimbangan antara precision dan recall.
- **Confusion Matrix:** Menampilkan perbandingan hasil prediksi dengan kelas sebenarnya.

### Perbandingan Hasil Model

Hasil evaluasi kedua model akan ditampilkan dalam tabel berikut setelah proses training dan testing selesai.

| Model | Accuracy | Precision | Recall | F1-Score |
|---|---|---|---|---|
| CNN | - | - | - | - |
| MobileNetV2 | - | - | - | - |

Grafik perbandingan dan confusion matrix akan ditambahkan berdasarkan hasil pengujian model.

## 6. Web Application

Model yang telah dilatih akan diintegrasikan ke dalam aplikasi berbasis web.

Aplikasi ini dirancang agar pengguna dapat:

1. Mengakses halaman aplikasi.
2. Mengunggah gambar organisme.
3. Melakukan proses klasifikasi menggunakan model yang tersedia.
4. Melihat hasil prediksi kelas organisme.

Pengembangan aplikasi akan memperhatikan desain UI/UX agar mudah digunakan dan responsif.

**Teknologi Deployment:** Akan ditentukan setelah implementasi aplikasi selesai.

## 7. Live Demo

Link aplikasi yang telah di-deploy akan ditambahkan setelah proses deployment selesai.

**Live Demo:** Belum tersedia.

## 8. Teknologi yang Digunakan

Teknologi dan library yang direncanakan dalam pengembangan project ini meliputi:

- **Python:** Bahasa pemrograman utama.
- **TensorFlow / Keras:** Pengembangan dan pelatihan model Deep Learning.
- **NumPy:** Pengolahan data numerik.
- **Pandas:** Pengolahan dan analisis data.
- **Matplotlib:** Visualisasi data dan hasil evaluasi.
- **Scikit-learn:** Evaluasi performa model.
- **Flask:** Pengembangan aplikasi berbasis web.

## 9. Author

**Kanaya Desya Putri Wijaya-165**
