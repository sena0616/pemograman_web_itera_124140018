from typing import List, Optional

from ..models.book import Book
from .category import CategoryService
from .errors import DuplicateError, InvalidReferenceError

MAX_INT = 2147483647


class BookService:
    """Logika bisnis buku."""

    @staticmethod
    def get_all(dbsession, category_id: Optional[int] = None) -> List[Book]:
        query = dbsession.query(Book).filter(Book.is_active == True)  # noqa: E712
        if category_id is not None:
            query = query.filter(Book.category_id == category_id)
        return query.order_by(Book.id).all()

    @staticmethod
    def get_by_id(dbsession, book_id: int) -> Optional[Book]:
        """Ambil buku AKTIF berdasarkan id (None jika tidak ada)."""
        if book_id > MAX_INT:
            return None
        book = dbsession.get(Book, book_id)
        if book is None or not book.is_active:
            return None
        return book

    @staticmethod
    def get_by_isbn(dbsession, isbn: str) -> Optional[Book]:
        return dbsession.query(Book).filter(Book.isbn == isbn).first()

    @staticmethod
    def _ensure_category(dbsession, category_id: int) -> None:
        if CategoryService.get_by_id(dbsession, category_id) is None:
            raise InvalidReferenceError('Category not found', 'category_id')

    @staticmethod
    def create(dbsession, data: dict) -> Book:
        if BookService.get_by_isbn(dbsession, data['isbn']):
            raise DuplicateError('Book with this ISBN already exists', 'isbn')
        BookService._ensure_category(dbsession, data['category_id'])
        book = Book(**data)
        dbsession.add(book)
        dbsession.flush()
        return book

    @staticmethod
    def update(dbsession, book: Book, data: dict) -> Book:
        if 'category_id' in data and data['category_id'] != book.category_id:
            BookService._ensure_category(dbsession, data['category_id'])
        for field, value in data.items():
            setattr(book, field, value)
        dbsession.flush()
        dbsession.refresh(book)  # muat ulang relasi category setelah pindah kategori
        return book

    @staticmethod
    def delete(dbsession, book: Book) -> None:
        """Soft delete."""
        book.is_active = False
        dbsession.flush()
