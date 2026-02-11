# Web Automation Testing Portfolio - E-Commerce System

## Deskripsi Proyek
Proyek ini merupakan framework pengujian otomatis yang dibangun untuk memvalidasi alur bisnis utama pada platform e-commerce. Pengujian mencakup seluruh proses pengguna, mulai dari pendaftaran akun hingga penyelesaian transaksi pembayaran. Framework ini dirancang menggunakan desain pola Page Object Model (POM) untuk memastikan kode mudah dipelihara dan dikembangkan dalam jangka panjang.

## Teknologi yang Digunakan
- **Bahasa Pemrograman**: Python 3.12
- **Framework Otomasi**: Selenium WebDriver
- **Test Runner**: Pytest
- **Laporan Pengujian**: Pytest-HTML
- **Design Pattern**: Page Object Model (POM)

## Skenario Pengujian Utama

### 1. End-to-End (E2E) Transaction Journey
- Registrasi pengguna baru dengan data dinamis.
- Implementasi strategi sinkronisasi (Explicit Wait) untuk menangani latensi database pada server.
- Proses login otentikasi.
- Pencarian dan pemilihan beberapa produk sekaligus.
- Validasi alur checkout hingga muncul konfirmasi pembayaran sukses.

### 2. Negative Testing & Validasi Form
- **Invalid Login**: Memastikan sistem memberikan pesan peringatan yang tepat saat pengguna menggunakan kredensial yang salah.
- **Field Validation**: Memverifikasi fungsi validasi form jika pengguna mengosongkan input wajib (*required fields*).

## Struktur Proyek
```text
Portfolio_Erlina_QA_Web/
├── pages/                # Page Object classes
├── tests/                # Test scripts (Positive & Negative)
├── reports/              # Test execution reports
├── conftest.py           # Selenium driver configuration
└── requirements.txt      # Project dependencies

```

## Cara Menjalankan Pengujian

1. **Install Dependensi**:
Pastikan Anda berada di direktori proyek, lalu jalankan perintah berikut:
```bash
pip install -r requirements.txt

```
2. **Eksekusi Pengujian Utama (E2E Mega Test)**:
Jalankan perintah ini untuk melakukan tes lengkap dan menghasilkan laporan HTML:
```bash
pytest -v -s --html=reports/report_mega_erlina.html --self-contained-html tests/test_ecommerce_mega.py

```
3. **Eksekusi Pengujian Negatif (Negative Login)**:
Jalankan perintah ini untuk memvalidasi penanganan error pada sistem:
```bash
pytest -v -s tests/test_negative_login.py

```
