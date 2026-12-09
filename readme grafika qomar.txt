# 🌅 Danau Senja dan Perahu

## 📌 Deskripsi Proyek

**Danau Senja dan Perahu** merupakan aplikasi animasi 2D sederhana yang dibuat menggunakan bahasa pemrograman Python. Aplikasi ini menampilkan suasana pemandangan danau pada waktu senja dengan berbagai objek, seperti matahari, awan, gunung, pepohonan, kincir angin, dan perahu.

Proyek ini dibuat untuk memenuhi tugas Ujian Tengah Semester (UTS) mata kuliah **Grafika Komputer**.

Tujuan proyek ini adalah menerapkan konsep dasar grafika komputer, khususnya algoritma pembentukan objek, transformasi geometri 2D, dan animasi.

## 🎯 Tujuan Pembuatan

1. Memahami konsep dasar grafika komputer 2D.
2. Menerapkan algoritma DDA dan Midpoint Circle.
3. Membuat objek menggunakan Polygon.
4. Menerapkan transformasi geometri 2D.
5. Membuat animasi objek menggunakan Python.
6. Memahami pengaturan FPS dan Z-order.

## 🛠️ Teknologi dan Library

Teknologi yang digunakan dalam proyek ini:

- **Bahasa Pemrograman:** Python
- **Editor:** Thonny
- **Tkinter:** Membuat tampilan grafis dan objek 2D.
- **Math:** Membantu perhitungan transformasi geometri.

Tidak memerlukan instalasi Pygame karena program menggunakan Tkinter bawaan Python.

## 📚 Konsep Grafika Komputer yang Digunakan

### 1. Algoritma DDA (Digital Differential Analyzer)

Digunakan untuk menggambar garis pada beberapa objek, seperti:
- Tiang perahu.
- Gelombang air.
- Pantulan cahaya matahari.
- Rumput.

### 2. Algoritma Midpoint Circle

Digunakan untuk membentuk objek lingkaran, seperti:
- Matahari.
- Bagian tengah kincir angin.

### 3. Polygon

Digunakan untuk membentuk objek geometris, seperti:
- Gunung.
- Pepohonan.
- Badan perahu.
- Layar perahu.
- Baling-baling kincir angin.

## 🔄 Transformasi Geometri 2D

Proyek ini menerapkan beberapa transformasi geometri, yaitu:

| Transformasi | Penerapan |
|---|---|
| Translasi | Pergerakan perahu dan awan |
| Rotasi | Perputaran baling-baling kincir angin |
| Scaling | Perubahan ukuran matahari |
| Refleksi | Bayangan perahu pada permukaan danau |

## 🎬 Animasi dan Pengaturan FPS

Animasi dijalankan menggunakan fungsi `animate()` dan `root.after()`.

Pengaturan animasi:
- Target FPS: 30 FPS.
- Interval: 33 milidetik.
- Perahu bergerak dari kiri ke kanan.
- Awan bergerak melintasi langit.
- Kincir angin berputar.
- Matahari mengalami perubahan ukuran.

Program juga menerapkan konsep **Z-order** untuk mengatur urutan lapisan objek agar tampilan animasi terlihat lebih teratur.

## ⌨️ Kontrol Keyboard

| Tombol | Fungsi |
|---|---|
| Space | Menghentikan sementara / melanjutkan animasi |
| Panah Atas (↑) | Mempercepat animasi |
| Panah Bawah (↓) | Memperlambat animasi |
| R | Mengulang animasi |
| Escape | Keluar dari program |

## 🚀 Cara Menjalankan Program

1. Pastikan Python sudah terinstal di komputer.
2. Buka aplikasi Thonny.
3. Unduh atau salin file `danau_senja.py`.
4. Buka file tersebut melalui Thonny.
5. Klik tombol **Run** atau tekan `F5`.
6. Animasi Danau Senja dan Perahu akan ditampilkan.

## 📂 Struktur File

```text
Danau-Senja-dan-Perahu/
│
├── danau_senja.py
└── README.md
```

## 👩‍💻 Identitas Pembuat

- **Nama:** Qomaruzaman
- **NIM:** 2455201024
- **Program Studi:** Ilmu Komputer
- **Fakultas:** Ilmu Eksakta
- **Universitas:** Universitas Nahdlatul Ulama Blitar
- **Mata Kuliah:** Grafika Komputer
- **Tugas:** Ujian Tengah Semester (UTS)

## 📝 Kesimpulan

Melalui proyek Danau Senja dan Perahu, konsep grafika komputer 2D dapat diterapkan untuk membuat sebuah animasi sederhana yang menarik. Proyek ini menggabungkan algoritma pembentukan objek, transformasi geometri, dan teknik animasi menggunakan Python.

---

**Terima kasih telah mengunjungi repository Danau Senja dan Perahu! 🌅**