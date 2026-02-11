# Portfolio Quality Assurance - Erlina Febiola Nainggolan

Saya adalah seorang QA Tester yang berfokus pada pengujian fungsionalitas, keamanan input, dan manajemen siklus hidup pengujian perangkat lunak. Portofolio ini mendokumentasikan proses pengujian komprehensif pada platform e-commerce **Practice Software Testing (ToolShop)** untuk memastikan kualitas sistem dari sisi fungsionalitas dan pengalaman pengguna.

## Ringkasan Proyek

Proyek ini mencakup seluruh siklus pengujian (STLC), mulai dari analisis kebutuhan, perancangan test case, hingga pelaporan bug secara mendetail.

* **Total Test Case**: 149 Skenario (Manual Testing)
* **Persentase Kelulusan**: 94% (140 Pass)
* **Temuan Bug**: 9 Laporan Bug (1 Critical, 5 High, 2 Medium, 1 Low)
* **Teknologi**: Google Sheets, GitHub, SQL, Postman

## Kemampuan Teknis

### 1. Manual Testing & Test Design

Saya merancang skenario pengujian menggunakan teknik *Equivalence Partitioning* dan *Boundary Value Analysis* untuk mencakup kasus positif dan negatif.

* **Cakupan Fitur**: Customer Registration, Login, My Account, Shopping Cart, dan Filtering System.
* **Validasi Input**: Melakukan pengujian mendalam pada tipe data (alfabet/numerik) dan karakter spesial untuk mencegah kerusakan integritas data.

### 2. Database Validation (SQL)

Melakukan pengecekan langsung pada database untuk memastikan data yang diinput melalui UI tersimpan dengan benar.

* **Kueri**: Menggunakan perintah `SELECT`, `WHERE`, dan `JOIN` untuk verifikasi data pengguna dan transaksi.
* **Integritas Data**: Memastikan tidak ada duplikasi data atau kesalahan format pada field sensitif seperti Postal Code dan Phone Number.

### 3. API Testing (Postman)

Memvalidasi layer backend untuk memastikan komunikasi antara client dan server berjalan sesuai kontrak API pada endpoint Autentikasi dan Manajemen Produk.

## Laporan Temuan Bug (Bug Report)

Berdasarkan eksekusi 149 test case, berikut adalah beberapa temuan bug utama yang didokumentasikan:

| Bug ID | Fitur | Judul Bug | Masalah Utama | Severity |
| --- | --- | --- | --- | --- |
| **BUG_LOG_011** | Login | Logika Reset Password Cacat | Password dinyatakan berhasil diperbarui tanpa adanya input password baru dari pengguna. | **Critical** |
| **BUG_REG_014** | Registration | Validasi Nama Lemah | Field First/Last Name dapat menerima input angka tanpa adanya blokade sistem. | **High** |
| **BUG_REG_020** | Registration | Karakter Spesial pada Phone | Sistem menerima simbol khusus (!@#$) pada field nomor telepon, berisiko pada celah keamanan. | **High** |
| **BUG_SC_009** | Shopping Cart | No Offline Handler | Sistem tidak memberikan pesan error saat checkout dilakukan dalam kondisi internet terputus (Freeze). | **Medium** |
| **BUG_LOG_004** | Login | Shortcut Enter Mati | Tombol "Enter" pada keyboard tidak merespon untuk submit form login. | **Low** |

## Metodologi Kerja

1. **Requirement Analysis**: Menganalisis dokumentasi fitur aplikasi ToolShop.
2. **Test Planning**: Menyusun strategi pengujian berdasarkan prioritas fitur (Registration & Checkout).
3. **Execution**: Menjalankan pengujian manual secara bertahap dan mendokumentasikan hasil aktual.
4. **Reporting**: Menyusun laporan bug dan ringkasan eksekusi untuk evaluasi kualitas aplikasi.

## Informasi Kontak

* **LinkedIn**: [Erlina Febiola Nainggolan](https://www.linkedin.com/in/erlina-febiola-nainggolan-293b11368/)
* **GitHub**: [github.com/Erlina130104](https://github.com/Erlina130104)
* **Email**: erlinanainggolan130104@gmail.com
