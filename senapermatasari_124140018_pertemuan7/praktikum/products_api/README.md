# ProductsAPI (Praktikum Pertemuan 7)
REST API produk: Pyramid + SQLAlchemy + Alembic + Marshmallow + PostgreSQL.
Database: `products_api_db`. Paket Python: `products_api`.

## Endpoint
| Method | URL | Sukses |
|---|---|---|
| GET | /api/v1/products | 200 |
| POST | /api/v1/products | 201 (400 bila validasi gagal / SKU duplikat) |
| GET | /api/v1/products/{id} | 200 (404) |
| PUT | /api/v1/products/{id} | 200 (parsial, SKU tidak bisa diubah) |
| DELETE | /api/v1/products/{id} | 204 (soft delete) |

## Menjalankan
```bash
cp .env.example .env
alembic -c development.ini upgrade head
python -m products_api.scripts.initialize_db
pserve development.ini
pytest tests/test_products.py
```
Perbaikan dari modul: driver `postgresql+psycopg2`, dan 404 berformat JSON (`views/notfound.py`).
