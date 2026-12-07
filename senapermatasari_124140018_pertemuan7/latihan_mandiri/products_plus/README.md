# ProductsPlus (Latihan Mandiri)
Pengembangan dari praktikum ProductsAPI. Database: `products_plus_db`.

1. **Migrasi Alembic kedua**: kolom `stock` (`server_default='0'` agar aman untuk data lama). Uji `downgrade -1` lalu `upgrade head`.
2. **GET /api/v1/products** mendukung `q` (nama/SKU), `min_price`, `max_price`,
   `sort` (`name|price|created_at|stock`, awalan `-` = menurun), `page`, `per_page` (maks 100).
   Respons: `{"data": [...], "meta": {"page","per_page","total","pages"}}`. Angka salah -> 400.
3. **POST /api/v1/products/{id}/restore**: membatalkan soft delete (409 bila sudah aktif, 404 bila tidak ada).

```bash
cp .env.example .env
alembic -c development.ini upgrade head
python -m products_plus.scripts.initialize_db
pserve development.ini
pytest        # 17 test
```
