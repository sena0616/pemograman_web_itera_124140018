# Basis Data: SQLAlchemy, Alembic & Pyramid

## Identitas Praktikan

| | |
|---|---|
| Nama | Sena Permata Sari |
| NIM | 124140018 |
| Kelas | RA |
| Pertemuan | 7 |
| Mata Kuliah | Praktikum Pengembangan Aplikasi Web - Teknik Informatika ITERA |

## Daftar Isi

1. [Struktur Folder](#struktur-folder)
2. [Persiapan Umum](#persiapan-umum)
3. [Praktikum: ProductsAPI](#1-praktikum-productsapi)
4. [Tugas: BookstoreAPI](#2-tugas-bookstoreapi)
5. [Latihan Mandiri: ProductsPlus](#3-latihan-mandiri-productsplus)
6. [Bonus: Frontend React](#4-bonus-frontend-react)
7. [Troubleshooting](#troubleshooting)

## Struktur Folder

```
senapermatasari_124140018_pertemuan7/
├── praktikum/
│   └── products_api/        # hands-on Langkah 1-8 (REST API produk)
├── tugas/
│   └── bookstore_api/       # tugas: REST API toko buku (Category 1-N Book)
├── latihan_mandiri/
│   └── products_plus/       # latihan: kolom stock, search, pagination, restore
├── bonus_react/             # bonus: frontend React untuk API produk praktikum
├── ss/
│   └── tugas/               # screenshot tugas
├── .gitignore
└── README.md
```

Tiap proyek backend memiliki struktur yang sama:

```
<proyek>/
├── <paket>/
│   ├── __init__.py          # entry point, JSON renderer, CORS
│   ├── routes.py
│   ├── alembic/             # env.py, versions/
│   ├── models/              # meta.py, base.py, model entitas
│   ├── schemas/             # validasi Marshmallow
│   ├── services/            # logika bisnis
│   ├── views/               # endpoint API, cors.py, notfound.py
│   └── scripts/initialize_db.py   # seeding data awal
├── tests/                   # conftest.py dan file test
├── development.ini, testing.ini, production.ini
└── .env.example
```

## Persiapan Umum

Prasyarat: Python 3.10+ (minimal 3.9), PostgreSQL 12+, Git, VS Code. Node.js 20/22 LTS hanya untuk bonus React.

```bash
# 1. Masuk ke salah satu proyek, misalnya:
cd praktikum/products_api

# 2. Buat dan aktifkan virtual environment
python -m venv venv
source venv/bin/activate          # Windows PowerShell: venv\Scripts\Activate.ps1

# 3. Instal dependensi
pip install -e ".[testing]"
pip install "sqlalchemy>=2.0.31" "psycopg2-binary>=2.9.10" python-dotenv "marshmallow>=3.19.0,<4.0.0"

# 4. Konfigurasi .env (isi password PostgreSQL Anda)
cp .env.example .env              # Windows: copy .env.example .env
```

Isi `.env` (sesuaikan `DB_NAME` dengan proyek):

```env
DB_USER=postgres
DB_PASSWORD=isi_password_anda
DB_HOST=localhost
DB_PORT=5432
DB_NAME=products_api_db
APP_SECRET=ganti_dengan_secret
DEBUG=true
```

| Proyek | `DB_NAME` | Nama paket Python |
|---|---|---|
| praktikum/products_api | `products_api_db` | `products_api` |
| tugas/bookstore_api | `bookstore_api_db` | `bookstore_api` |
| latihan_mandiri/products_plus | `products_plus_db` | `products_plus` |

Buat database sebelum migrasi:

```bash
psql -U postgres -h localhost
CREATE DATABASE products_api_db;
\q
```

> File `.env`, `venv/`, `__pycache__/`, dan `node_modules/` tidak ikut di-push (sudah di `.gitignore`).

Catatan teknis: driver ditulis eksplisit `postgresql+psycopg2` di `models/__init__.py`, karena SQLAlchemy 2.1 mengganti driver default `postgresql` ke psycopg v3. Untuk REST API, halaman 404 dikembalikan dalam format JSON (`views/notfound.py`).

Perintah umum (jalankan di folder proyek, venv aktif):

```bash
alembic -c development.ini upgrade head                 # terapkan migrasi
alembic -c development.ini history                      # riwayat migrasi
alembic -c development.ini revision --autogenerate -m "pesan"   # migrasi baru
alembic -c development.ini downgrade -1                 # rollback satu langkah
python -m <nama_paket>.scripts.initialize_db            # seeding data awal
pserve development.ini                                  # jalankan server: http://localhost:6543
pytest                                                  # jalankan test (SQLite, tidak menyentuh PostgreSQL)
```

---

# 1. Praktikum: ProductsAPI

Folder: `praktikum/products_api`. REST API pengelolaan produk dengan arsitektur berlapis
(Models, Views, Schemas, Services, Migration) mengikuti Langkah 1-8 pada modul.

| Langkah | Isi |
|---|---|
| 1 | Persiapan lingkungan: venv, cookiecutter `pyramid-cookiecutter-starter` (jinja2 + sqlalchemy) |
| 2 | Konfigurasi database: `.env`, `__init__.py`, `alembic/env.py`, CORS |
| 3 | Model: `meta.py` (naming convention), `base.py` (`BaseModel`), `product.py` |
| 4 | Migrasi Alembic dan seeding 2 produk (Laptop Premium, Smartphone Pro) |
| 5 | Schema Marshmallow: `ProductSchema`, `ProductCreateSchema`, `ProductUpdateSchema` |
| 6 | Service layer: `ProductService` (termasuk soft delete) |
| 7 | Routes, 5 view CRUD, dan handler preflight CORS |
| 8 | Uji dengan curl dan unit test pytest |

### Endpoint

Base URL: `http://localhost:6543/api/v1`

| Method | Endpoint | Fungsi | Status Sukses |
|---|---|---|---|
| GET | `/products` | Daftar produk aktif | 200 |
| POST | `/products` | Buat produk (cek SKU unik) | 201 (400 bila tidak valid / SKU duplikat) |
| GET | `/products/{id}` | Detail produk aktif | 200 (404) |
| PUT | `/products/{id}` | Update parsial (SKU tidak dapat diubah) | 200 |
| DELETE | `/products/{id}` | Soft delete (`is_active = False`) | 204 |

Validasi: `name` 2-100 karakter, `price` minimal 0.01, `sku` 5-50 karakter, `description` maksimal 500 karakter.

### Menjalankan

```bash
cd praktikum/products_api
alembic -c development.ini upgrade head
python -m products_api.scripts.initialize_db
pserve development.ini
pytest tests/test_products.py
```

---

# 2. Tugas: BookstoreAPI

Folder: `tugas/bookstore_api`. REST API pengelolaan **kategori dan buku** dengan Python Pyramid, SQLAlchemy ORM, Alembic, Marshmallow, dan PostgreSQL.

## Ringkasan Fitur

- 2 model berelasi: `Category` (1) -> (N) `Book` dengan foreign key dan `relationship` SQLAlchemy.
- CRUD lengkap untuk kedua model (Create, Read All, Read Detail, Update, Delete).
- Validasi masukan dan keluaran dengan Marshmallow.
- Service layer (`CategoryService`, `BookService`) untuk logika bisnis.
- Migrasi database dengan Alembic.
- Pengujian dengan pytest (22 test).
- Header CORS dan handler preflight `OPTIONS`.

## Relasi Antar Model

```
+------------------+          +----------------------+
|   categories     | 1      N |        books         |
+------------------+----------+----------------------+
| id (PK)          |          | id (PK)              |
| name (unique)    |          | title                |
| description      |          | author               |
| is_active        |          | isbn (unique)        |
| created_at       |          | price                |
| updated_at       |          | stock                |
+------------------+          | is_active            |
                              | category_id (FK) ----+--> categories.id
                              | created_at           |
                              | updated_at           |
                              +----------------------+
```

- Satu `Category` memiliki banyak `Book`; setiap `Book` wajib punya tepat satu `Category`.
- Di SQLAlchemy: `Category.books` <-> `Book.category` (`back_populates`).
- Foreign key: `books.category_id` -> `categories.id` (`fk_books_category_id_categories`).

### Aturan Bisnis (di Service Layer)

| Aturan | Respons |
|---|---|
| Nama kategori harus unik | 400 |
| ISBN buku harus unik | 400 |
| Buku hanya boleh dibuat / dipindah ke kategori yang ada dan aktif | 400 `Category not found` |
| Kategori yang masih punya buku aktif tidak boleh dihapus | 409 Conflict |
| Delete bersifat **soft delete** (`is_active = False`) | 204 |
| ISBN tidak dapat diubah lewat PUT | 400 |

### Validasi Data (Marshmallow)

| Field | Aturan |
|---|---|
| `category.name` | wajib, 2-100 karakter |
| `category.description` | maks 500 karakter, boleh `null` |
| `book.title` | wajib, 2-150 karakter |
| `book.author` | wajib, 2-100 karakter |
| `book.isbn` | wajib, 10-20 karakter (angka dan tanda hubung) |
| `book.price` | wajib, minimal 0.01 |
| `book.stock` | bilangan bulat >= 0 (default 0) |
| `book.category_id` | wajib, bilangan bulat >= 1 |

## Struktur Proyek

```
tugas/bookstore_api/
├── bookstore_api/
│   ├── __init__.py           # entry point, JSON renderer, CORS
│   ├── routes.py
│   ├── alembic/              # env.py, versions/
│   ├── models/               # meta.py, base.py, category.py, book.py
│   ├── schemas/              # category.py, book.py (Marshmallow)
│   ├── services/             # category.py, book.py, errors.py
│   ├── views/                # category.py, book.py, cors.py, utils.py, notfound.py
│   └── scripts/initialize_db.py   # seeding data awal
├── tests/                    # conftest.py, test_models.py, test_api.py
├── development.ini
├── testing.ini
└── .env.example
```

![Struktur proyek](ss/tugas/01_struktur_proyek.png)

## Instalasi dan Migrasi

```bash
cd tugas/bookstore_api
# venv, instal dependensi, dan .env: lihat bagian "Persiapan Umum" (DB_NAME=bookstore_api_db)

alembic -c development.ini upgrade head                  # membuat tabel categories dan books
python -m bookstore_api.scripts.initialize_db            # 3 kategori + 5 buku, aman diulang
```

Hasil migrasi dan foreign key `books.category_id` di PostgreSQL:

![Migrasi Alembic dan relasi FK](ss/tugas/02_alembic_dan_relasi_fk.png)

Data buku dan kategori (JOIN):

![Data relasi JOIN](ss/tugas/03_data_relasi_join.png)

## Menjalankan Server

```bash
pserve development.ini
```

API berjalan di `http://localhost:6543`.

## Daftar Endpoint

Base URL: `http://localhost:6543/api/v1`

### Categories

| Method | Endpoint | Fungsi | Status |
|---|---|---|---|
| GET | `/categories` | Daftar kategori aktif (dengan `book_count`) | 200 |
| POST | `/categories` | Buat kategori | 201 / 400 |
| GET | `/categories/{id}` | Detail kategori | 200 / 404 |
| PUT | `/categories/{id}` | Update parsial | 200 / 400 / 404 |
| DELETE | `/categories/{id}` | Soft delete (ditolak bila punya buku aktif) | 204 / 404 / 409 |
| GET | `/categories/{id}/books` | Daftar buku pada kategori | 200 / 404 |

### Books

| Method | Endpoint | Fungsi | Status |
|---|---|---|---|
| GET | `/books` | Daftar buku aktif, filter opsional `?category_id=` | 200 / 400 |
| POST | `/books` | Buat buku | 201 / 400 |
| GET | `/books/{id}` | Detail buku (memuat `category`) | 200 / 404 |
| PUT | `/books/{id}` | Update parsial (termasuk pindah kategori) | 200 / 400 / 404 |
| DELETE | `/books/{id}` | Soft delete | 204 / 404 |

## Pengujian API (curl)

```bash
# Buat kategori
curl -X POST http://localhost:6543/api/v1/categories \
  -H "Content-Type: application/json" \
  -d '{"name":"History","description":"Buku sejarah"}'

# Buat buku pada kategori (ganti category_id sesuai hasil di atas)
curl -X POST http://localhost:6543/api/v1/books \
  -H "Content-Type: application/json" \
  -d '{"title":"Sapiens","author":"Yuval Noah Harari","isbn":"9780062316097","price":18.5,"stock":7,"category_id":4}'

# Filter buku berdasarkan kategori
curl "http://localhost:6543/api/v1/books?category_id=1"

# Pindahkan buku ke kategori lain
curl -X PUT http://localhost:6543/api/v1/books/6 \
  -H "Content-Type: application/json" \
  -d '{"category_id":2,"price":20}'

# Hapus kategori yang masih punya buku aktif -> 409
curl -i -X DELETE http://localhost:6543/api/v1/categories/4
```

Hasil pengujian:

![curl - GET dan filter](ss/tugas/04_curl_api_1.png)

![curl - POST dan validasi](ss/tugas/04_curl_api_2.png)

![curl - aturan 409 dan pindah kategori](ss/tugas/04_curl_api_3.png)

## Pengujian Otomatis (pytest)

```bash
pytest -v
```

Test memakai SQLite (`testing.ini`) sehingga **tidak menyentuh** database PostgreSQL development.

| File | Cakupan |
|---|---|
| `tests/test_models.py` | relasi `Category` <-> `Book`, default `stock` dan `is_active`, timestamp |
| `tests/test_api.py` | semua endpoint kategori dan buku, validasi, duplikat, 404, filter, soft delete, aturan 409, CORS |

Total: 22 test.

![Hasil pytest](ss/tugas/05_pytest.png)

---

# 3. Latihan Mandiri: ProductsPlus

Folder: `latihan_mandiri/products_plus`. Pengembangan dari ProductsAPI (database `products_plus_db`):

1. **Migrasi Alembic kedua:** kolom `stock` ditambahkan ke tabel `products` yang sudah berisi data
   (`server_default='0'` agar aman), diuji dengan `downgrade -1` lalu `upgrade head`.
2. **Pencarian, filter, sort, dan pagination** pada `GET /api/v1/products`:

   | Query | Fungsi |
   |---|---|
   | `q` | cari pada nama atau SKU (tidak peka huruf besar/kecil) |
   | `min_price`, `max_price` | filter rentang harga |
   | `sort` | `name`, `price`, `created_at`, `stock`; awalan `-` untuk menurun |
   | `page`, `per_page` | pagination (`per_page` maksimal 100) |

   Respons: `{"data": [...], "meta": {"page", "per_page", "total", "pages"}}`. Angka yang salah memberi 400.
3. **Restore soft delete:** `POST /api/v1/products/{id}/restore` (200; 409 bila sudah aktif; 404 bila tidak ada).

```bash
cd latihan_mandiri/products_plus
alembic -c development.ini upgrade head
python -m products_plus.scripts.initialize_db
pserve development.ini
pytest        # 17 test
```

---

# 4. Bonus: Frontend React

Folder: `bonus_react`. Frontend React (JSX murni) + Vite + React Router + Tailwind CSS v4 + Fetch API,
mengikuti panduan bonus pada modul. Terhubung ke API produk praktikum (`praktikum/products_api`)
di `http://localhost:6543/api/v1`.

Fitur: daftar produk, detail produk, form tambah/edit (validasi klien dan pesan error dari server), dan hapus produk.

```bash
# terminal 1: backend
cd praktikum/products_api
pserve development.ini

# terminal 2: frontend
cd bonus_react
npm install
npm run dev        # http://localhost:5173
```

Struktur `src/`:

```
src/
├── api/productApi.js
├── components/product/   # ProductItem.jsx, ProductList.jsx
├── pages/                # ProductListPage.jsx, ProductDetailPage.jsx, ProductFormPage.jsx
├── App.jsx
└── index.css
```

---

## Troubleshooting

| Masalah | Solusi |
|---|---|
| `psycopg2.OperationalError` | Pastikan PostgreSQL berjalan dan isi `.env` benar |
| Port 5432 bentrok (Docker) | Ubah mapping ke `5433:5432` dan set `DB_PORT=5433` |
| `relation "..." does not exist` | Jalankan `alembic -c development.ini upgrade head` |
| `DuplicateTable` saat pytest | Pastikan `__init__.py`, `alembic/env.py`, dan `models/__init__.py` tidak menimpa URL SQLite milik `testing.ini` |
| `Category not found` saat membuat buku | Pastikan `category_id` ada dan kategorinya aktif |
| Error CORS di browser (bonus React) | Pastikan backend berjalan di `localhost:6543` dan `views/cors.py` terdaftar |