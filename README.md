# Koleksi Latihan OOP Python

Repositori ini berisi kumpulan file latihan Pemrograman Berorientasi Objek (OOP) Python, yang mendemonstrasikan berbagai konsep seperti pewarisan, polimorfisme, enkapsulasi, abstraksi, dan lainnya. Setiap file fokus pada aspek berbeda dari OOP melalui contoh praktis seperti karakter game, sistem inventaris, dan implementasi kelas dasar.

## Penulis

- **Dean Gavrilla Azora Pribadi / 7**
- **Mahardika Arfuri / 17**

## Gambaran File

Hasil Output games_rpg.py
![Hasil Output games_rpg.py](./images/Cuplikan%20layar%202026-04-06%20103359.png)

Hasil Output games.rpg.py
![Hasil Output games.rpg.py](./images/image.png)

Hasil Output games.py (Punya Dean Gavrilla Azora Pribadi)
![Hasil Output games.py](./images/dh8a7y7wd.png)

Hasil Output inventaris.py
![Hasil Output inventaris.py](./images/ydue1x1e2d.png)

Hasil Output praktik oop.py (Punya Mahardika Arfuri)
![Hasil Output praktik oop.py](./images/8d7qwyd98dawd.png)

### 1. `praktik oop.py`

Pengantar komprehensif terhadap dasar-dasar OOP di Python. File ini mencakup contoh-contoh:

- Pembuatan kelas dasar (misalnya, `Kucing`, `Hewan`, `AkunBank`)
- Pewarisan dan polimorfisme (misalnya, `Burung` mewarisi dari `Hewan`)
- Kelas abstrak dan antarmuka (misalnya, `Kendaraan`, `TombolInterface`)
- Enkapsulasi dengan atribut privat (misalnya, saldo rekening bank)
- OOP lanjutan dengan kelas mirip game (`Hero`, `Mage`) termasuk dekorator properti untuk manajemen HP
- Polimorfisme dalam aksi dengan berbagai jenis hero dan simulasi pertempuran

**Fitur Utama:**

- Mendemonstrasikan duck typing dengan fungsi `tes_suara()`
- Termasuk mekanik pertempuran dengan kalkulasi kerusakan
- Menunjukkan penggunaan `@property` dan `@setter` yang tepat untuk validasi data

### 2. `game_rpg.py`

Simulasi game bergaya RPG yang fokus pada statistik karakter dan kemampuan khusus. File ini mengimplementasikan:

- Kelas `Agent` dengan atribut seperti HP, serangan, tingkat kritis, pertahanan, dan penetrasi
- Sistem manajemen energi dengan regenerasi
- Mekanik serangan kritis menggunakan peluang acak
- Kemampuan khusus: Kelas `Shimotsuki` yang mengurangi pertahanan musuh seiring waktu dengan efek stacking
- Simulasi pertempuran antara karakter seperti Billy dan Hoshimi

**Fitur Utama:**

- Kalkulasi kerusakan realistis dengan mempertimbangkan pertahanan dan penetrasi
- Sistem debuff stacking untuk gameplay strategis
- Penggunaan kemampuan berbasis energi dengan validasi biaya

### 3. `games.py`

Sistem game modular yang menekankan polimorfisme dan pewarisan. File ini mencakup:

- Kelas dasar `Hero` dengan manajemen HP melalui metode getter/setter
- Subkelas seperti `Mage`, `Archer`, dan `Fighter` dengan kemampuan unik
- Kelas dasar abstrak (`GameUnit`) untuk entitas game yang dapat diperluas
- Demonstrasi polimorfisme dengan metode `serang()` yang seragam di berbagai jenis hero
- Sistem hero pertempuran dengan gaya serangan yang bervariasi

**Fitur Utama:**

- Enkapsulasi dengan atribut HP privat dan validasi
- Perilaku polimorfik dalam simulasi pasukan
- Sistem kemampuan untuk `Mage` dengan konsumsi mana

### 4. `inventaris.py`

Sistem manajemen inventaris untuk barang elektronik, menampilkan OOP dalam logika bisnis. File ini mencakup:

- Kelas dasar abstrak `BarangElektronik` dengan manajemen stok
- Pewarisan untuk produk spesifik: `Laptop` dan `Smartphone`
- Kalkulasi pajak dan logika harga
- Pemrosesan transaksi polimorfik

**Fitur Utama:**

- Validasi stok untuk mencegah nilai negatif
- Harga dinamis dengan tarif pajak berbeda per jenis produk
- Ringkasan transaksi dengan rincian terperinci

### 5. `game.rpg.py`

Kerangka kerja RPG berbasis karakter dengan kelas spesifik peran. File ini mendemonstrasikan:

- Kelas dasar `Character` dengan atribut inti (HP, energi, serangan, pertahanan, peluang/kerusakan brute)
- Subkelas untuk peran berbeda: `Frontliner`, `Mage`, `Marksman`, `Assassin`, `Support`
- Mekanik pertempuran dengan pengali kerusakan brute
- Manajemen kesehatan dan energi

**Fitur Utama:**

- Sistem serangan brute berbasis acak untuk pertempuran yang tidak dapat diprediksi
- Penyeimbangan statistik spesifik peran
- Simulasi pertempuran dasar antara karakter

## Cara Menjalankan

1. Pastikan Anda telah menginstal Python 3.x di sistem Anda.
2. Kloning atau unduh repositori ke mesin lokal Anda.
3. Navigasi ke direktori `d:\Coding\SMK TELKOM\XI RPL 3\Python\OOP`.
4. Jalankan salah satu file Python menggunakan perintah:
   ```
   python <nama_file>.py
   ```
   Contoh:
   ```
   python praktik oop.py
   ```
5. Amati output konsol untuk demonstrasi konsep OOP.

## Persyaratan

- Python 3.x
- Tidak ada pustaka eksternal yang diperlukan (menggunakan modul bawaan `random` dan `abc`)

## Tujuan Pembelajaran

Koleksi ini bertujuan untuk membantu pembelajar memahami:

- Desain kelas dan instansiasi
- Hierarki pewarisan
- Penggantian metode dan polimorfisme
- Enkapsulasi dengan atribut privat
- Kelas abstrak dan antarmuka
- Dekorator properti untuk akses terkontrol
- Aplikasi praktis OOP dalam sistem game dan inventaris

## Berkontribusi

Jangan ragu untuk melakukan fork repositori ini dan menambahkan lebih banyak contoh OOP atau meningkatkan kode yang ada. Pull request diterima!

## Lisensi

Proyek ini untuk tujuan pendidikan. Tidak ada lisensi spesifik yang diterapkan.
