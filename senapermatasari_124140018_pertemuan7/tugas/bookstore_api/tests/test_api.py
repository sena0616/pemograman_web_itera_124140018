import pytest


# ---------- helper ----------
def make_category(testapp, name='Programming', **extra):
    payload = {'name': name, 'description': 'Buku teknologi'}
    payload.update(extra)
    return testapp.post_json('/api/v1/categories', payload, status='*')


def book_payload(category_id, **extra):
    payload = {
        'title': 'Clean Code',
        'author': 'Robert C. Martin',
        'isbn': '9780132350884',
        'price': 45.5,
        'stock': 10,
        'category_id': category_id,
    }
    payload.update(extra)
    return payload


@pytest.fixture
def category(testapp):
    res = make_category(testapp)
    assert res.status_code == 201
    return res.json


# ---------- home & CORS ----------
def test_home(testapp):
    res = testapp.get('/')
    assert res.json == {'status': 'ok', 'service': 'BookstoreAPI'}


def test_cors_preflight(testapp):
    res = testapp.options('/api/v1/books', status=200)
    assert res.headers['Access-Control-Allow-Origin'] == '*'
    assert 'PUT' in res.headers['Access-Control-Allow-Methods']


# ---------- categories ----------
def test_create_category(testapp):
    res = make_category(testapp)
    assert res.status_code == 201
    assert res.json['name'] == 'Programming'
    assert res.json['book_count'] == 0
    assert res.json['id'] is not None


def test_create_category_validation_error(testapp):
    res = make_category(testapp, name='X')
    assert res.status_code == 400
    assert 'name' in res.json['errors']


def test_create_category_duplicate_name(testapp, category):
    res = make_category(testapp)
    assert res.status_code == 400
    assert res.json['errors']['name'] == ['Category with this name already exists']


def test_create_category_invalid_json(testapp):
    res = testapp.post('/api/v1/categories', 'bukan json',
                       content_type='application/json', status=400)
    assert res.json['errors']['body'] == ['Invalid JSON payload']


def test_list_and_get_category(testapp, category):
    listing = testapp.get('/api/v1/categories')
    assert [c['id'] for c in listing.json] == [category['id']]
    detail = testapp.get(f"/api/v1/categories/{category['id']}")
    assert detail.json['name'] == 'Programming'


def test_get_category_not_found(testapp):
    testapp.get('/api/v1/categories/9999', status=404)
    testapp.get('/api/v1/categories/99999999999999', status=404)


def test_update_category(testapp, category):
    res = testapp.put_json(
        f"/api/v1/categories/{category['id']}", {'description': 'Baru'}
    )
    assert res.json['description'] == 'Baru'
    assert res.json['name'] == 'Programming'  # tidak berubah (parsial)


def test_delete_empty_category(testapp, category):
    testapp.delete(f"/api/v1/categories/{category['id']}", status=204)
    testapp.get(f"/api/v1/categories/{category['id']}", status=404)
    assert testapp.get('/api/v1/categories').json == []


# ---------- books ----------
def test_create_book_returns_nested_category(testapp, category):
    res = testapp.post_json('/api/v1/books', book_payload(category['id']))
    assert res.status_code == 201
    assert res.json['isbn'] == '9780132350884'
    assert res.json['category'] == {'id': category['id'], 'name': 'Programming'}


def test_create_book_invalid_category(testapp):
    res = testapp.post_json('/api/v1/books', book_payload(9999), status=400)
    assert res.json['errors']['category_id'] == ['Category not found']


def test_create_book_validation_errors(testapp, category):
    res = testapp.post_json(
        '/api/v1/books',
        book_payload(category['id'], price=0, isbn='abc', title='A'),
        status=400,
    )
    assert {'price', 'isbn', 'title'} <= set(res.json['errors'])


def test_create_book_duplicate_isbn(testapp, category):
    testapp.post_json('/api/v1/books', book_payload(category['id']), status=201)
    res = testapp.post_json('/api/v1/books', book_payload(category['id']), status=400)
    assert res.json['errors']['isbn'] == ['Book with this ISBN already exists']


def test_list_books_filter_by_category(testapp, category):
    other = make_category(testapp, name='Fiction').json
    testapp.post_json('/api/v1/books', book_payload(category['id']))
    testapp.post_json('/api/v1/books', book_payload(
        other['id'], title='Laskar Pelangi', isbn='9789793062792'))

    assert len(testapp.get('/api/v1/books').json) == 2
    filtered = testapp.get('/api/v1/books', {'category_id': other['id']}).json
    assert [b['title'] for b in filtered] == ['Laskar Pelangi']
    testapp.get('/api/v1/books', {'category_id': 'abc'}, status=400)


def test_get_update_book(testapp, category):
    created = testapp.post_json('/api/v1/books', book_payload(category['id'])).json
    url = f"/api/v1/books/{created['id']}"
    assert testapp.get(url).json['title'] == 'Clean Code'

    res = testapp.put_json(url, {'price': 50.0, 'stock': 3})
    assert res.json['price'] == 50.0
    assert res.json['stock'] == 3
    assert res.json['isbn'] == '9780132350884'


def test_update_book_move_category(testapp, category):
    other = make_category(testapp, name='Fiction').json
    created = testapp.post_json('/api/v1/books', book_payload(category['id'])).json
    res = testapp.put_json(
        f"/api/v1/books/{created['id']}", {'category_id': other['id']}
    )
    assert res.json['category']['name'] == 'Fiction'


def test_update_book_rejects_isbn_change(testapp, category):
    created = testapp.post_json('/api/v1/books', book_payload(category['id'])).json
    res = testapp.put_json(
        f"/api/v1/books/{created['id']}", {'isbn': '1234567890'}, status=400
    )
    assert 'isbn' in res.json['errors']


def test_soft_delete_book(testapp, category):
    created = testapp.post_json('/api/v1/books', book_payload(category['id'])).json
    url = f"/api/v1/books/{created['id']}"
    testapp.delete(url, status=204)
    testapp.get(url, status=404)
    assert testapp.get('/api/v1/books').json == []


# ---------- relasi: aturan bisnis ----------
def test_cannot_delete_category_with_active_books(testapp, category):
    book = testapp.post_json('/api/v1/books', book_payload(category['id'])).json
    res = testapp.delete(f"/api/v1/categories/{category['id']}", status=409)
    assert 'active book' in res.json['errors']['category'][0]

    # setelah buku dihapus (soft), kategori boleh dihapus
    testapp.delete(f"/api/v1/books/{book['id']}", status=204)
    testapp.delete(f"/api/v1/categories/{category['id']}", status=204)


def test_category_books_endpoint_and_book_count(testapp, category):
    testapp.post_json('/api/v1/books', book_payload(category['id']))
    books = testapp.get(f"/api/v1/categories/{category['id']}/books").json
    assert len(books) == 1
    detail = testapp.get(f"/api/v1/categories/{category['id']}").json
    assert detail['book_count'] == 1
