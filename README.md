# Tugas Pemrograman Web

**Nama:** Sena Permatasari  
**NIM:** 124140018  
**Program Studi:** Teknik Informatika  
**Institusi:** Institut Teknologi Sumatera (ITERA)

## Deskripsi Repository

Repository ini berisi kumpulan hasil praktikum dan tugas mata kuliah Pemrograman Web. Materi yang dikerjakan mencakup JavaScript Dasar, JavaScript Next Gen (ES6+), pengembangan aplikasi berbasis React menggunakan Vite, dasar-dasar pemrograman Python, Pemrograman Berorientasi Objek (OOP) dengan Python, pengembangan aplikasi web menggunakan Pyramid Framework dan PostgreSQL, serta pengembangan REST API berlapis dengan SQLAlchemy, Alembic, dan Marshmallow.

## Daftar Pertemuan

| No | Materi | Folder |
|---|---|---|
| 01 | JavaScript Dasar | [Pertemuan 1](senapermatasari_124140018_pertemuan1/) |
| 02 | JavaScript Next Gen (ES6+) | [Pertemuan 2](senapermatasari_124140018_pertemuan2/) |
| 03 | React Basics | [Pertemuan 3](Sena_Permatasari_124140018_pertemuan3/) |
| 04 | Python Dasar | [Pertemuan 4](senapermatasari_124140018_pertemuan4/) |
| 05 | Python OOP | [Pertemuan 5](senapermatasari_124140018_pertemuan5/) |
| 06 | Pyramid dan PostgreSQL | [Pertemuan 6](senapermatasari_124140018_pertemuan6/) |
| 07 | Basis Data: SQLAlchemy, Alembic & Pyramid | [Pertemuan 7](senapermatasari_124140018_pertemuan7/) |

---

## Pertemuan 1 — JavaScript Dasar

### Deskripsi

Pertemuan pertama membahas konsep dasar JavaScript sebagai bahasa pemrograman untuk membangun interaksi dan logika pada halaman web.

### Materi yang Dipelajari

- Variabel dan tipe data
- Operator JavaScript
- Percabangan dan perulangan
- Function
- Array dan Object
- Dasar manipulasi DOM
- Event handling

### Hasil Praktikum

Pada pertemuan ini dilakukan latihan penggunaan sintaks dasar JavaScript untuk memahami cara mengolah data, menerapkan logika pemrograman, serta menambahkan interaksi pada halaman web.

**[Lihat Hasil Pertemuan 1](senapermatasari_124140018_pertemuan1/)**

---

## Pertemuan 2 — JavaScript Next Gen (ES6+)

### Deskripsi

Pertemuan kedua membahas penerapan fitur modern JavaScript ES6+ dalam pengembangan aplikasi web. Fitur tersebut digunakan untuk membuat kode lebih terstruktur, mudah dibaca, dan efisien.

### Materi yang Dipelajari

- Penggunaan `let` dan `const`
- Arrow Function
- Template Literals
- Destructuring
- Spread dan Rest Operator
- Array Methods
- Modules
- Promise dan Async/Await

### Hasil Tugas

Pada pertemuan ini dibuat aplikasi pengelolaan tugas dengan tampilan dashboard, daftar tugas, form penambahan tugas, indikator hati, serta desain responsif untuk perangkat mobile.

### Dokumentasi Pertemuan 2

#### 1. Halaman Dashboard

Menampilkan halaman utama aplikasi pengelolaan tugas.

![Dashboard](senapermatasari_124140018_pertemuan2/SS/01-dashboard.png)

#### 2. Daftar Tugas

Menampilkan daftar tugas yang tersedia dalam aplikasi.

![Daftar Tugas](senapermatasari_124140018_pertemuan2/SS/02-daftar-tugas.png)

#### 3. Form Tugas

Menampilkan form untuk memasukkan data tugas.

![Form Tugas](senapermatasari_124140018_pertemuan2/SS/03-form-tugas.png)

#### 4. Indikator Hati Berkurang

Menampilkan perubahan jumlah hati pada aplikasi.

![Hati Berkurang](senapermatasari_124140018_pertemuan2/SS/04-hati-berkurang.png)

#### 5. Tampilan Mobile

Menampilkan tampilan aplikasi pada ukuran layar mobile.

![Mobile](senapermatasari_124140018_pertemuan2/SS/05-mobile.png)

**[Lihat Hasil Pertemuan 2](senapermatasari_124140018_pertemuan2/)**

---

## Pertemuan 3 — React Basics

### Deskripsi

Pertemuan ketiga membahas pengembangan aplikasi web menggunakan React dan Vite, mulai dari pembuatan komponen, pengelolaan state, routing, Context API, hingga unit testing.

Pada pertemuan ini terdapat dua project, yaitu **My React App** sebagai hasil praktikum dan **BookNest** sebagai tugas.

### 1. My React App — Praktikum

My React App merupakan project yang dibuat untuk mengimplementasikan konsep-konsep dasar React sesuai materi praktikum.

**Materi yang Diimplementasikan:**

- Setup React menggunakan Vite
- Components dan Props
- State Management dan React Hooks
- Routing menggunakan React Router
- Custom Hooks
- Context API
- Unit Testing

**[Lihat My React App](Sena_Permatasari_124140018_pertemuan3/my-react-app/)**

### 2. BookNest — Tugas

BookNest merupakan aplikasi manajemen koleksi buku pribadi yang dibuat menggunakan React dan Vite.

Aplikasi ini memungkinkan pengguna mengelola daftar buku, melakukan pencarian, memfilter koleksi, dan melihat statistik buku.

**Fitur BookNest:**

- Menambahkan buku baru
- Mengedit informasi buku
- Menghapus buku
- Mencari buku berdasarkan judul atau penulis
- Memfilter buku berdasarkan status
- Menampilkan statistik koleksi buku
- Menyimpan data menggunakan localStorage
- Navigasi antarhalaman menggunakan React Router
- Pengelolaan state dengan Context API
- Unit Testing menggunakan Vitest

### Dokumentasi BookNest

#### 1. Halaman Home

Menampilkan halaman utama aplikasi BookNest.

![Home BookNest](Sena_Permatasari_124140018_pertemuan3/BookNest/SS/home.png)

#### 2. Halaman My Books

Menampilkan koleksi buku yang tersimpan dalam aplikasi.

![My Books](Sena_Permatasari_124140018_pertemuan3/BookNest/SS/my-books.png)

#### 3. Form Tambah Buku

Menampilkan form untuk menambahkan data buku baru.

![Tambah Buku](Sena_Permatasari_124140018_pertemuan3/BookNest/SS/tambah-buku.png)

#### 4. Halaman Statistik

Menampilkan ringkasan dan statistik koleksi buku.

![Statistik](Sena_Permatasari_124140018_pertemuan3/BookNest/SS/stats.png)

#### 5. Hasil Unit Testing

Pengujian BookNest menggunakan Vitest dengan hasil 10 tests passed.

![Unit Testing](Sena_Permatasari_124140018_pertemuan3/BookNest/SS/unit-test.png)

**[Lihat Project BookNest](Sena_Permatasari_124140018_pertemuan3/BookNest/)**

---

## Pertemuan 4 — Python Dasar

### Deskripsi

Pertemuan keempat membahas dasar-dasar pemrograman Python, mulai dari pengenalan sintaks, variabel, tipe data, struktur kendali, fungsi, hingga modularitas menggunakan modul dan package.

### Materi yang Dipelajari

- Pengenalan dan eksekusi Python
- Variabel dan tipe data
- Struktur kendali
- Modularitas dan fungsi
- Struktur data
- Modul dan package Python

### Hasil Praktikum

Pada pertemuan ini dibuat beberapa program untuk menerapkan materi Python, yaitu program perhitungan BMI, pengolahan nilai mahasiswa, serta penggunaan modul operasi matematika.

### Dokumentasi Pertemuan 4

#### 1. Pengujian Program BMI dengan Kategori Normal

Menampilkan hasil perhitungan BMI dengan kategori normal.

![BMI Normal](senapermatasari_124140018_pertemuan4/Screenshot/01-tugas1-bmi-normal.png)

#### 2. Pengujian Program BMI dengan Kategori Berat Berlebih

Menampilkan hasil perhitungan BMI dengan kategori berat berlebih.

![BMI Berat Berlebih](senapermatasari_124140018_pertemuan4/Screenshot/02-tugas1-bmi-berlebih.png)

#### 3. Validasi Input Program BMI

Menampilkan validasi terhadap input yang tidak sesuai.

![Validasi BMI](senapermatasari_124140018_pertemuan4/Screenshot/03-tugas1-bmi-validasi-input.png)

#### 4. Pengujian Program BMI dengan Kategori Berat Badan Kurang

Menampilkan hasil perhitungan BMI dengan kategori berat badan kurang.

![BMI Berat Kurang](senapermatasari_124140018_pertemuan4/Screenshot/04-tugas1-bmi-kurang.png)

#### 5. Pengujian Program BMI dengan Kategori Obesitas

Menampilkan hasil perhitungan BMI dengan kategori obesitas.

![BMI Obesitas](senapermatasari_124140018_pertemuan4/Screenshot/05-tugas2-bmi-obesitas.png)

#### 6. Hasil Pengolahan Data dan Tabel Nilai Mahasiswa

Menampilkan hasil pengolahan data nilai mahasiswa dalam bentuk tabel.

![Tabel Nilai Mahasiswa](senapermatasari_124140018_pertemuan4/Screenshot/06-tugas2-tabel-nilai-mahasiswa.png)

#### 7. Implementasi Modul pada Program Utama

Menampilkan penggunaan fungsi dari modul `math_operations.py` melalui `main.py`.

![Program Utama](senapermatasari_124140018_pertemuan4/Screenshot/07-tugas3-main.png)

#### 8. Pemeriksaan Kode Menggunakan Pycodestyle

Menampilkan hasil pemeriksaan kode berdasarkan standar PEP 8.

![Pycodestyle](senapermatasari_124140018_pertemuan4/Screenshot/08-cek-pep8-pycodestyle.png)

#### 9. Pengujian Modul Secara Langsung

Menampilkan pengujian fungsi pada modul `math_operations.py` secara langsung.

![Pengujian Modul](senapermatasari_124140018_pertemuan4/Screenshot/09-tugas3-uji-modul-langsung.png)

**[Lihat Hasil Pertemuan 4](senapermatasari_124140018_pertemuan4/)**

---

## Pertemuan 5 — Python OOP

### Deskripsi

Pertemuan kelima membahas Pemrograman Berorientasi Objek (Object-Oriented Programming) pada Python, mulai dari konsep objek dan class, pewarisan, enkapsulasi, polimorfisme, hingga abstract class. Materi diterapkan dalam latihan terbimbing, latihan mandiri, dan tugas berupa sistem manajemen perpustakaan.

### Materi yang Dipelajari

- Everything is Object pada Python
- Pemrograman prosedural vs OOP
- Class dan Object
- Inheritance (pewarisan)
- Encapsulation (enkapsulasi)
- Polymorphism
- Abstract Class

### Struktur Folder

| Folder | Isi |
|---|---|
| `latihan/` | 7 file latihan terbimbing sesuai materi (objek, prosedural vs OOP, class, inheritance, encapsulation, polymorphism, abstract class) |
| `latihan_mandiri/` | 6 file latihan mandiri (toko online, kartu buku, armada truk, gaji karyawan, siaran notifikasi, layanan penyimpanan) |
| `tugas_perpustakaan/` | Tugas utama: program manajemen perpustakaan (`library_item.py`, `member.py`, `library.py`, `main.py`) |
| `ss/` | Screenshot hasil menjalankan program |

### Hasil Praktikum

Pada latihan terbimbing dan latihan mandiri dibuat berbagai program kecil untuk mempraktikkan setiap konsep OOP. Pada bagian tugas dibuat program manajemen perpustakaan berbasis menu yang memiliki class terpisah untuk item perpustakaan, anggota, dan pengelolaan perpustakaan.

**Fitur Program Perpustakaan:**

- Menampilkan katalog item perpustakaan
- Menampilkan item yang tersedia
- Menambahkan item baru
- Mencari item
- Meminjam dan mengembalikan item
- Penerapan enkapsulasi pada data item

### Dokumentasi Pertemuan 5

#### 1. Menu Katalog dan Item Tersedia

Menampilkan menu program untuk melihat katalog dan item yang tersedia.

![Menu Katalog Tersedia](senapermatasari_124140018_pertemuan5/ss/menu_katalog_tersedia.png)

#### 2. Menu Tambah Item

Menampilkan menu untuk menambahkan item baru ke perpustakaan.

![Menu Tambah Item](senapermatasari_124140018_pertemuan5/ss/menu_tambah_item.png)

#### 3. Menu Cari, Pinjam, dan Kembali

Menampilkan menu pencarian serta proses peminjaman dan pengembalian item.

![Menu Cari Pinjam Kembali](senapermatasari_124140018_pertemuan5/ss/menu_cari_pinjam_kembali.png)

#### 4. Katalog Perpustakaan

Menampilkan hasil katalog item perpustakaan.

![Perpus Katalog](senapermatasari_124140018_pertemuan5/ss/perpus_katalog.png)

#### 5. Menambah Item

Menampilkan hasil penambahan item pada perpustakaan.

![Perpus Tambah](senapermatasari_124140018_pertemuan5/ss/perpus_tambah.png)

#### 6. Pencarian Item

Menampilkan hasil pencarian item pada perpustakaan.

![Perpus Cari](senapermatasari_124140018_pertemuan5/ss/perpus_cari.png)

#### 7. Peminjaman Item

Menampilkan hasil proses peminjaman item.

![Perpus Pinjam](senapermatasari_124140018_pertemuan5/ss/perpus_pinjam.png)

#### 8. Pengujian Enkapsulasi

Menampilkan penerapan enkapsulasi pada data program.

![Perpus Enkapsulasi](senapermatasari_124140018_pertemuan5/ss/perpus_enkapsulasi.png)

**[Lihat Hasil Pertemuan 5](senapermatasari_124140018_pertemuan5/)**

---

## Pertemuan 6 — Pyramid dan PostgreSQL

### Deskripsi

Pertemuan keenam membahas pengembangan aplikasi web menggunakan Pyramid Framework dengan PostgreSQL sebagai sistem manajemen basis data. Praktikum ini menerapkan SQLAlchemy sebagai ORM dan Alembic untuk mengelola migrasi database.

### Materi yang Dipelajari

- Pengenalan Pyramid Framework
- Konfigurasi koneksi PostgreSQL
- Penggunaan SQLAlchemy ORM
- Pembuatan Model dan Database Migration
- Implementasi REST API
- Operasi CRUD (Create, Read, Update, Delete)

### Hasil Praktikum

Pada pertemuan ini dibuat aplikasi pengelolaan data mahasiswa dan mata kuliah menggunakan Pyramid dan PostgreSQL.

**Fitur CRUD Mahasiswa:**

- Menampilkan seluruh data mahasiswa
- Melihat detail mahasiswa berdasarkan ID
- Menambahkan data mahasiswa
- Memperbarui data mahasiswa
- Menghapus data mahasiswa

**Fitur CRUD Matakuliah:**

- Menampilkan seluruh data mata kuliah
- Melihat detail mata kuliah berdasarkan ID
- Menambahkan data mata kuliah
- Memperbarui data mata kuliah
- Menghapus data mata kuliah

### Endpoint API

**Mahasiswa**

| Method | Endpoint | Keterangan |
|---|---|---|
| GET | `/api/mahasiswa` | Menampilkan seluruh data mahasiswa |
| GET | `/api/mahasiswa/{id}` | Menampilkan detail mahasiswa |
| POST | `/api/mahasiswa` | Menambahkan mahasiswa |
| PUT | `/api/mahasiswa/{id}` | Memperbarui data mahasiswa |
| DELETE | `/api/mahasiswa/{id}` | Menghapus mahasiswa |

**Matakuliah**

| Method | Endpoint | Keterangan |
|---|---|---|
| GET | `/api/matakuliah` | Menampilkan seluruh data mata kuliah |
| GET | `/api/matakuliah/{id}` | Menampilkan detail mata kuliah |
| POST | `/api/matakuliah` | Menambahkan mata kuliah |
| PUT | `/api/matakuliah/{id}` | Memperbarui data mata kuliah |
| DELETE | `/api/matakuliah/{id}` | Menghapus mata kuliah |

### Dokumentasi Pertemuan 6

#### 1. Struktur Project

Menampilkan struktur folder dan file project Pyramid.

![Struktur Project](senapermatasari_124140018_pertemuan6/screenshot/01-struktur-project.png)

#### 2. Model Mahasiswa

Menampilkan implementasi model Mahasiswa menggunakan SQLAlchemy.

![Model Mahasiswa](senapermatasari_124140018_pertemuan6/screenshot/02-model-mahasiswa.png)

#### 3. Model Matakuliah

Menampilkan implementasi model Matakuliah menggunakan SQLAlchemy.

![Model Matakuliah](senapermatasari_124140018_pertemuan6/screenshot/03-model-matakuliah.png)

#### 4. Migration Mahasiswa

Menampilkan proses migrasi tabel Mahasiswa menggunakan Alembic.

![Migration Mahasiswa](senapermatasari_124140018_pertemuan6/screenshot/04-migration-mahasiswa.png)

#### 5. Migration Matakuliah

Menampilkan proses migrasi tabel Matakuliah menggunakan Alembic.

![Migration Matakuliah](senapermatasari_124140018_pertemuan6/screenshot/05-migration-matakuliah.png)

#### 6. CRUD Mahasiswa

Menampilkan proses Create dan Read data mahasiswa.

![CRUD Mahasiswa Create Read](senapermatasari_124140018_pertemuan6/screenshot/06a-crud-mahasiswa-create-read.png)

Menampilkan proses Update dan Delete data mahasiswa.

![CRUD Mahasiswa Update Delete](senapermatasari_124140018_pertemuan6/screenshot/06b-crud-mahasiswa-update-delete.png)

#### 7. CRUD Matakuliah

Menampilkan proses Create dan Read data mata kuliah.

![CRUD Matakuliah Create Read](senapermatasari_124140018_pertemuan6/screenshot/07a-crud-matakuliah-create-read.png)

Menampilkan proses Update dan Delete data mata kuliah.

![CRUD Matakuliah Update Delete](senapermatasari_124140018_pertemuan6/screenshot/07b-crud-matakuliah-update-delete.png)

**[Lihat Hasil Pertemuan 6](senapermatasari_124140018_pertemuan6/)**

---

## Pertemuan 7 — Basis Data: SQLAlchemy, Alembic & Pyramid

### Deskripsi

Pertemuan ketujuh membahas pembangunan REST API yang terstruktur berlapis menggunakan Pyramid, SQLAlchemy ORM, Alembic, Marshmallow, dan PostgreSQL. Pemisahan tanggung jawab dilakukan pada lapisan Models, Views, Schemas, Services, dan Migration agar kode lebih rapi dan mudah dirawat.

### Materi yang Dipelajari

- Persiapan lingkungan Python, PostgreSQL, dan scaffold Pyramid dengan cookiecutter
- Konfigurasi koneksi database menggunakan `.env`
- Pemodelan data dengan SQLAlchemy ORM dan naming convention constraint
- Migrasi database dengan Alembic dan seeding data awal
- Validasi data masukan dan keluaran dengan Marshmallow
- Service layer untuk logika bisnis (termasuk soft delete)
- REST API, CORS, dan pengujian dengan curl serta pytest
- Bonus: antarmuka React yang terhubung ke API

### Hasil Praktikum

| Bagian | Isi |
|---|---|
| `praktikum/products_api` | Hands-on Langkah 1-8: REST API manajemen produk dengan 5 endpoint CRUD |
| `tugas/bookstore_api` | Tugas: REST API toko buku dengan 2 model berelasi (`Category` 1-N `Book`) |
| `latihan_mandiri/products_plus` | Latihan: migrasi kolom `stock`, pencarian, filter, sort, pagination, dan restore soft delete |
| `bonus_react` | Bonus: frontend React (Vite, React Router, Tailwind CSS v4) untuk API produk |

### Hasil Tugas — BookstoreAPI

Pada tugas ini dibuat REST API pengelolaan kategori dan buku. Satu kategori memiliki banyak buku, dihubungkan dengan foreign key `books.category_id` dan `relationship` SQLAlchemy dua arah.

**Fitur BookstoreAPI:**

- CRUD lengkap untuk kategori dan buku
- Validasi masukan dan keluaran dengan Marshmallow
- Service layer (`CategoryService` dan `BookService`)
- Migrasi database dengan Alembic dan seeding data awal
- Filter buku berdasarkan kategori (`?category_id=`)
- Soft delete, serta penolakan penghapusan kategori yang masih memiliki buku aktif (409)
- Pengujian otomatis dengan pytest (22 test)

### Endpoint API

**Categories**

| Method | Endpoint | Keterangan |
|---|---|---|
| GET | `/api/v1/categories` | Menampilkan kategori aktif beserta jumlah buku |
| POST | `/api/v1/categories` | Menambahkan kategori |
| GET | `/api/v1/categories/{id}` | Menampilkan detail kategori |
| PUT | `/api/v1/categories/{id}` | Memperbarui kategori |
| DELETE | `/api/v1/categories/{id}` | Menghapus kategori (soft delete) |
| GET | `/api/v1/categories/{id}/books` | Menampilkan buku pada kategori |

**Books**

| Method | Endpoint | Keterangan |
|---|---|---|
| GET | `/api/v1/books` | Menampilkan buku aktif (filter opsional `category_id`) |
| POST | `/api/v1/books` | Menambahkan buku |
| GET | `/api/v1/books/{id}` | Menampilkan detail buku |
| PUT | `/api/v1/books/{id}` | Memperbarui buku, termasuk pindah kategori |
| DELETE | `/api/v1/books/{id}` | Menghapus buku (soft delete) |

### Dokumentasi Pertemuan 7

#### 1. Struktur Project

Menampilkan struktur folder dan file project BookstoreAPI.

![Struktur Project](senapermatasari_124140018_pertemuan7/ss/tugas/01_struktur_proyek.png)

#### 2. Migrasi Alembic dan Relasi Foreign Key

Menampilkan riwayat migrasi Alembic dan foreign key `books.category_id` pada PostgreSQL.

![Migrasi Alembic dan Relasi FK](senapermatasari_124140018_pertemuan7/ss/tugas/02_alembic_dan_relasi_fk.png)

#### 3. Data Relasi Buku dan Kategori

Menampilkan data buku beserta kategorinya melalui query JOIN.

![Data Relasi JOIN](senapermatasari_124140018_pertemuan7/ss/tugas/03_data_relasi_join.png)

#### 4. Pengujian API dengan curl

Menampilkan pengujian GET, filter kategori, dan pembacaan data.

![Pengujian API 1](senapermatasari_124140018_pertemuan7/ss/tugas/04_curl_api_1.png)

Menampilkan pengujian POST dan validasi data.

![Pengujian API 2](senapermatasari_124140018_pertemuan7/ss/tugas/04_curl_api_2.png)

Menampilkan pengujian aturan penghapusan kategori (409) dan pemindahan buku antarkategori.

![Pengujian API 3](senapermatasari_124140018_pertemuan7/ss/tugas/04_curl_api_3.png)

#### 5. Hasil Pengujian pytest

Pengujian BookstoreAPI menggunakan pytest dengan hasil 22 tests passed.

![Hasil pytest](senapermatasari_124140018_pertemuan7/ss/tugas/05_pytest.png)

**[Lihat Hasil Pertemuan 7](senapermatasari_124140018_pertemuan7/)**

---

## Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| HTML | Struktur halaman web |
| CSS | Tampilan dan desain aplikasi |
| JavaScript | Logika dan interaksi aplikasi |
| React | Pengembangan antarmuka berbasis komponen |
| Vite | Development server dan build tool |
| React Router | Navigasi antarhalaman |
| Context API | Pengelolaan state global |
| localStorage | Penyimpanan data pada browser |
| Vitest | Pengujian aplikasi React |
| Tailwind CSS | Styling antarmuka pada bonus Pertemuan 7 |
| Python | Bahasa pemrograman untuk praktikum dasar dan OOP |
| Pyramid | Framework pengembangan aplikasi web Python |
| SQLAlchemy | ORM untuk mengelola interaksi dengan database |
| PostgreSQL | Sistem manajemen basis data relasional |
| Alembic | Pengelolaan migrasi database |
| Marshmallow | Validasi dan serialisasi data pada REST API |
| pytest | Pengujian otomatis aplikasi Python |

---

## Cara Menjalankan Project

### 1. Clone Repository

```bash
git clone https://github.com/sena0616/pemograman_web_itera_124140018.git
```

### 2. Pertemuan 1 dan 2

1. Buka folder pertemuan yang ingin dijalankan.
2. Buka file `index.html` menggunakan browser.
3. Aplikasi dapat digunakan sesuai fitur yang tersedia.

### 3. Pertemuan 3 — My React App

Masuk ke folder project:

```bash
cd Sena_Permatasari_124140018_pertemuan3/my-react-app
```

Install dependencies:

```bash
npm install
```

Jalankan development server:

```bash
npm run dev
```

### 4. Pertemuan 3 — BookNest

Masuk ke folder project:

```bash
cd Sena_Permatasari_124140018_pertemuan3/BookNest
```

Install dependencies:

```bash
npm install
```

Jalankan development server:

```bash
npm run dev
```

Buka alamat localhost yang ditampilkan pada terminal.

### 5. Menjalankan Unit Testing BookNest

Dari folder BookNest, jalankan:

```bash
npm test
```

### 6. Pertemuan 4 — Python Dasar

Pastikan Python sudah terpasang. Masuk ke folder Pertemuan 4, kemudian jalankan program yang ingin diuji.

Contoh menjalankan program BMI:

```bash
python tugas1_bmi.py
```

Menjalankan program pengolahan nilai mahasiswa:

```bash
python tugas2_nilai_mahasiswa.py
```

Menjalankan program utama:

```bash
python main.py
```

### 7. Pertemuan 5 — Python OOP

Pastikan Python sudah terpasang. Masuk ke folder Pertemuan 5:

```bash
cd senapermatasari_124140018_pertemuan5
```

Menjalankan salah satu file latihan, contohnya:

```bash
python latihan/03_inheritance.py
```

Menjalankan salah satu latihan mandiri, contohnya:

```bash
python latihan_mandiri/lat1_toko_online.py
```

Menjalankan program tugas perpustakaan:

```bash
cd tugas_perpustakaan
python main.py
```

### 8. Pertemuan 6 — Pyramid dan PostgreSQL

Pastikan Python dan PostgreSQL sudah terpasang. Buat dan aktifkan virtual environment, lalu masuk ke folder project Pertemuan 6.

Install dependencies sesuai konfigurasi project:

```bash
python -m pip install -e .
```

Konfigurasikan koneksi database PostgreSQL pada `development.ini`, kemudian jalankan migrasi database:

```bash
python -m alembic -c development.ini upgrade head
```

Jalankan aplikasi Pyramid:

```bash
python -m pyramid.scripts.pserve development.ini --reload
```

Buka aplikasi melalui browser pada:

```text
http://localhost:6543
```

### 9. Pertemuan 7 — SQLAlchemy, Alembic & Pyramid

Pastikan Python dan PostgreSQL sudah terpasang. Contoh berikut untuk project tugas (BookstoreAPI). Project praktikum dan latihan mandiri dijalankan dengan cara yang sama pada foldernya masing-masing.

Masuk ke folder project, buat dan aktifkan virtual environment:

```bash
cd senapermatasari_124140018_pertemuan7/tugas/bookstore_api
python -m venv venv
source venv/bin/activate          # Windows PowerShell: venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -e ".[testing]"
pip install "sqlalchemy>=2.0.31" "psycopg2-binary>=2.9.10" python-dotenv "marshmallow>=3.19.0,<4.0.0"
```

Salin `.env.example` menjadi `.env`, isi password PostgreSQL, lalu buat database `bookstore_api_db`:

```bash
cp .env.example .env              # Windows: copy .env.example .env
psql -U postgres -h localhost -c "CREATE DATABASE bookstore_api_db;"
```

Jalankan migrasi dan seeding data awal:

```bash
alembic -c development.ini upgrade head
python -m bookstore_api.scripts.initialize_db
```

Jalankan aplikasi Pyramid dan buka `http://localhost:6543/api/v1/books`:

```bash
pserve development.ini
```

Jalankan pengujian:

```bash
pytest -v
```

Untuk bonus React, jalankan backend `praktikum/products_api` lalu di folder `bonus_react` jalankan `npm install` dan `npm run dev` (`http://localhost:5173`). Dokumentasi lengkap ada di README pada folder Pertemuan 7.

---

## Kesimpulan

Melalui rangkaian praktikum ini, dipelajari dasar pengembangan web menggunakan JavaScript hingga penerapan framework React untuk membangun aplikasi yang lebih interaktif dan terstruktur. Selain itu, dipelajari pula dasar pemrograman Python, konsep pemrograman berorientasi objek, serta pengembangan aplikasi web menggunakan Pyramid Framework yang terintegrasi dengan PostgreSQL, hingga perancangan REST API berlapis dengan relasi antar model, validasi data, migrasi database, dan pengujian otomatis.

Praktikum memberikan pengalaman dalam mengelola komponen, state, navigasi, penyimpanan data, modularitas program, perancangan class, pengelolaan database, implementasi REST API, serta pengujian aplikasi.

---

**Sena Permatasari — 124140018**  
**Teknik Informatika — Institut Teknologi Sumatera**