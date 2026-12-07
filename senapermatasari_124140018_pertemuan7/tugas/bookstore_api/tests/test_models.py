from bookstore_api.models.book import Book
from bookstore_api.models.category import Category


def test_category_book_relationship(dbsession):
    """Relasi one-to-many Category <-> Book bekerja dua arah."""
    category = Category(name='Programming')
    dbsession.add(category)
    dbsession.flush()

    book = Book(
        title='Clean Code', author='Robert C. Martin',
        isbn='9780132350884', price=45.5, category_id=category.id,
    )
    dbsession.add(book)
    dbsession.flush()
    dbsession.refresh(category)

    assert book.id is not None
    assert book.category.name == 'Programming'
    assert category.books == [book]
    assert book.is_active is True
    assert book.stock == 0
    assert book.created_at is not None
