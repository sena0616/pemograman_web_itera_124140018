import pytest

from products_plus.models.product import Product


def test_product_model(dbsession):
    product = Product(name='Test Product', price=10.99, sku='TEST123')
    dbsession.add(product)
    dbsession.flush()

    assert product.id is not None
    assert product.created_at is not None
    assert product.is_active is True
    assert product.stock == 0


# ---------- helper ----------
ROWS = [
    ('Laptop Premium', 1299.99, 'LP1001', 15),
    ('Smartphone Pro', 899.99, 'SP2002', 40),
    ('Wireless Mouse', 19.99, 'WM3003', 120),
    ('Mechanical Keyboard', 79.5, 'KB4004', 60),
    ('USB-C Hub', 34.0, 'HB5005', 75),
]


@pytest.fixture
def seeded(testapp):
    for name, price, sku, stock in ROWS:
        res = testapp.post_json('/api/v1/products', {
            'name': name, 'price': price, 'sku': sku, 'stock': stock,
        })
        assert res.status_code == 201
    return testapp


def names(res):
    return [p['name'] for p in res.json['data']]


# ---------- CRUD dasar + stock ----------
def test_create_product_with_stock(testapp):
    res = testapp.post_json('/api/v1/products', {
        'name': 'Webcam HD', 'price': 45.9, 'sku': 'WC7007', 'stock': 9,
    })
    assert res.status_code == 201
    assert res.json['stock'] == 9


def test_create_product_negative_stock_rejected(testapp):
    res = testapp.post_json('/api/v1/products', {
        'name': 'Webcam HD', 'price': 45.9, 'sku': 'WC7007', 'stock': -1,
    }, status=400)
    assert 'stock' in res.json['errors']


def test_create_product_duplicate_sku(seeded):
    res = seeded.post_json('/api/v1/products', {
        'name': 'Dup', 'price': 1, 'sku': 'LP1001'}, status=400)
    assert res.json['errors']['sku'] == ['Product with this SKU already exists']


def test_update_product_stock(seeded):
    res = seeded.put_json('/api/v1/products/1', {'stock': 99})
    assert res.json['stock'] == 99


# ---------- pencarian / filter / sort / pagination ----------
def test_list_has_data_and_meta(seeded):
    res = seeded.get('/api/v1/products')
    assert res.json['meta'] == {'page': 1, 'per_page': 10, 'total': 5, 'pages': 1}
    assert len(res.json['data']) == 5


def test_search_by_name_case_insensitive(seeded):
    res = seeded.get('/api/v1/products', {'q': 'MOUSE'})
    assert names(res) == ['Wireless Mouse']
    assert res.json['meta']['total'] == 1


def test_search_by_sku(seeded):
    res = seeded.get('/api/v1/products', {'q': 'kb40'})
    assert names(res) == ['Mechanical Keyboard']


def test_filter_price_range(seeded):
    res = seeded.get('/api/v1/products', {'min_price': 30, 'max_price': 100})
    assert sorted(names(res)) == ['Mechanical Keyboard', 'USB-C Hub']


def test_sort_price_ascending_and_descending(seeded):
    asc = seeded.get('/api/v1/products', {'sort': 'price'})
    assert names(asc)[0] == 'Wireless Mouse'
    desc = seeded.get('/api/v1/products', {'sort': '-price'})
    assert names(desc)[0] == 'Laptop Premium'


def test_unknown_sort_falls_back_to_id(seeded):
    res = seeded.get('/api/v1/products', {'sort': 'bukan_kolom'})
    assert names(res)[0] == 'Laptop Premium'


def test_pagination(seeded):
    page1 = seeded.get('/api/v1/products', {'per_page': 2, 'page': 1, 'sort': 'name'})
    page3 = seeded.get('/api/v1/products', {'per_page': 2, 'page': 3, 'sort': 'name'})
    assert page1.json['meta'] == {'page': 1, 'per_page': 2, 'total': 5, 'pages': 3}
    assert len(page1.json['data']) == 2
    assert len(page3.json['data']) == 1  # halaman terakhir berisi sisa 1 produk


def test_per_page_is_capped(seeded):
    res = seeded.get('/api/v1/products', {'per_page': 100000})
    assert res.json['meta']['per_page'] == 100


def test_invalid_query_number_returns_400(seeded):
    res = seeded.get('/api/v1/products', {'min_price': 'murah'}, status=400)
    assert 'min_price' in res.json['errors']
    seeded.get('/api/v1/products', {'page': 'x'}, status=400)


# ---------- soft delete + restore ----------
def test_soft_delete_then_restore(seeded):
    seeded.delete('/api/v1/products/1', status=204)
    seeded.get('/api/v1/products/1', status=404)
    assert seeded.get('/api/v1/products').json['meta']['total'] == 4

    res = seeded.post('/api/v1/products/1/restore', status=200)
    assert res.json['is_active'] is True
    assert seeded.get('/api/v1/products/1').json['name'] == 'Laptop Premium'
    assert seeded.get('/api/v1/products').json['meta']['total'] == 5


def test_restore_active_product_conflict(seeded):
    res = seeded.post('/api/v1/products/1/restore', status=409)
    assert res.json['errors']['product'] == ['Product is already active']


def test_restore_unknown_product_404(testapp):
    testapp.post('/api/v1/products/9999/restore', status=404)
