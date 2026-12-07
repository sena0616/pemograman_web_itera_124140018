from typing import List, Optional

from ..models.book import Book
from ..models.category import Category
from .errors import ConflictError, DuplicateError

MAX_INT = 2147483647


class CategoryService:
    """Logika bisnis kategori."""

    @staticmethod
    def get_all(dbsession) -> List[Category]:
        return (
            dbsession.query(Category)
            .filter(Category.is_active == True)  # noqa: E712
            .order_by(Category.id)
            .all()
        )

    @staticmethod
    def get_by_id(dbsession, category_id: int) -> Optional[Category]:
        """Ambil kategori AKTIF berdasarkan id (None jika tidak ada)."""
        if category_id > MAX_INT:
            return None
        category = dbsession.get(Category, category_id)
        if category is None or not category.is_active:
            return None
        return category

    @staticmethod
    def get_by_name(dbsession, name: str) -> Optional[Category]:
        return dbsession.query(Category).filter(Category.name == name).first()

    @staticmethod
    def create(dbsession, data: dict) -> Category:
        if CategoryService.get_by_name(dbsession, data['name']):
            raise DuplicateError('Category with this name already exists', 'name')
        category = Category(**data)
        dbsession.add(category)
        dbsession.flush()
        return category

    @staticmethod
    def update(dbsession, category: Category, data: dict) -> Category:
        new_name = data.get('name')
        if new_name and new_name != category.name:
            if CategoryService.get_by_name(dbsession, new_name):
                raise DuplicateError('Category with this name already exists', 'name')
        for field, value in data.items():
            setattr(category, field, value)
        dbsession.flush()
        return category

    @staticmethod
    def delete(dbsession, category: Category) -> None:
        """Soft delete; ditolak (409) bila masih punya buku aktif."""
        active_books = (
            dbsession.query(Book)
            .filter(Book.category_id == category.id, Book.is_active == True)  # noqa: E712
            .count()
        )
        if active_books:
            raise ConflictError(
                f'Category still has {active_books} active book(s)', 'category'
            )
        category.is_active = False
        dbsession.flush()
