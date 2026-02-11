# Project: QA Manual Testing - Practice Software Testing (ToolShop)

Repositori ini berisi dokumentasi pengujian manual yang saya lakukan pada website **Practice Software Testing (ToolShop)**. Fokus utama pengujian adalah validasi fungsi registrasi, keamanan login, manajemen akun, dan alur keranjang belanja.

## Ringkasan Eksekusi Pengujian

* **Objek Tes**: [https://practicesoftwaretesting.com/](https://practicesoftwaretesting.com/)
* **Total Test Case**: 149 Skenario
* **Jumlah PASS**: 140
* **Jumlah FAILED**: 9
* **Persentase Keberhasilan**: 94%

## Cakupan Pengujian

1. **Customer Registration**: Validasi input field, format data, dan batasan karakter.
2. **Login**: Verifikasi kredensial, shortcut keyboard, dan alur reset password.
3. **My Account**: Sinkronisasi data profil dan penanganan jaringan (offline mode).
4. **Shopping Cart**: Validasi kuantitas produk dan respon sistem saat checkout.
5. **Katalog & Navigasi**: Pengujian filter produk, kategori, dan fungsionalitas pencarian.

## Laporan Bug (Bug Report)

Ditemukan 9 bug selama proses eksekusi pengujian. Detail setiap temuan adalah sebagai berikut:

| Bug ID | Fitur | Judul Bug | Langkah Reproduksi | Expected Result | Actual Result | Dampak | Severity |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **BUG_REG_014** | Registration | Nama menerima input angka | Isi field First/Last Name dengan angka lalu klik Register. | Sistem menolak input angka. | Registrasi berhasil dengan nama angka. | Data identitas user tidak valid. | High |
| **BUG_REG_017** | Registration | City/State menerima angka | Isi field City/State dengan angka saat registrasi. | Muncul error pesan invalid format. | Sistem meloloskan registrasi. | Kualitas data alamat buruk. | High |
| **BUG_REG_018** | Registration | Postal Code di bawah 5 digit | Input kode pos kurang dari 5 karakter. | Muncul error Postal Code invalid. | Registrasi tetap diproses. | Alur logistik terganggu. | Medium |
| **BUG_REG_019** | Registration | Postal Code menerima huruf | Masukkan karakter alfabet pada field Postal Code. | Sistem menolak input non-numeric. | Huruf diizinkan masuk ke database. | Data kode pos rusak. | High |
| **BUG_REG_020** | Registration | Field pendaftaran menerima simbol | Input simbol (!@#$) pada field pendaftaran. | Validasi error karakter spesial. | Sistem tidak memfilter simbol. | Potensi celah SQL Injection. | High |
| **BUG_LOG_004** | Login | Shortcut Enter tidak merespon | Tekan tombol Enter pada keyboard untuk login. | Sistem memproses login otomatis. | Tidak ada respon dari sistem. | Navigasi user terhambat. | Low |
| **BUG_LOG_011** | Login | Logika reset password tidak valid | Jalankan alur ganti password sampai selesai. | Sistem wajib meminta password baru. | Password ganti tanpa input baru. | Risiko keamanan akun fatal. | Critical |
| **BUG_MA_011** | My Account | Tidak ada offline handler | Klik menu profil saat koneksi internet mati. | Muncul pesan Network Error. | Halaman menampilkan data cache. | Informasi tidak akurat. | Medium |
| **BUG_SC_009** | Shopping Cart | No Feedback saat checkout offline | Klik checkout saat internet terputus. | Muncul notifikasi error koneksi. | Sistem diam (freeze). | User menganggap web rusak. | Medium |

## Dokumentasi Tambahan

Seluruh detail skenario pengujian (Positive & Negative Case) beserta langkah-langkah lengkapnya dapat dilihat pada file **Test_Case_Erlina.xlsx** yang tersedia di repositori ini.

---
