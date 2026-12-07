# BookstoreAPI (Tugas Pertemuan 7)
- Nama: `Sena Permata Sari`  NIM: `124140018`

## Relasi model
`Category` (1) --- (N) `Book`. Tabel `books.category_id` adalah foreign key ke `categories.id`
(`Category.books` <-> `Book.category` via `relationship(back_populates=...)`).

Aturan bisnis (di service layer):
- Nama kategori dan ISBN buku harus unik (400 bila duplikat).
- Buku hanya bisa dibuat/dipindah ke kategori aktif yang ada (400 `Category not found`).
- Soft delete (`is_active=False`) untuk kategori dan buku.
- Kategori yang masih punya buku aktif tidak boleh dihapus (409).
- ISBN tidak bisa diubah lewat PUT.

## Endpoint
| Method | URL | Keterangan |
|---|---|---|
| GET/POST | /api/v1/categories | list (dengan `book_count`) / buat |
| GET/PUT/DELETE | /api/v1/categories/{id} | detail / update parsial / soft delete |
| GET | /api/v1/categories/{id}/books | buku pada kategori |
| GET | /api/v1/books?category_id= | list buku (filter opsional) |
| POST | /api/v1/books | buat buku (respons memuat `category`) |
| GET/PUT/DELETE | /api/v1/books/{id} | detail / update parsial / soft delete |

## Menjalankan
```bash
cp .env.example .env            # DB_NAME=bookstore_api_db
# buat database: CREATE DATABASE bookstore_api_db;
alembic -c development.ini upgrade head
python -m bookstore_api.scripts.initialize_db
pserve development.ini          # http://localhost:6543
pytest                          # 22 test (model, relasi, semua endpoint)
```
Migrasi baru: `alembic -c development.ini revision --autogenerate -m "pesan"`.
