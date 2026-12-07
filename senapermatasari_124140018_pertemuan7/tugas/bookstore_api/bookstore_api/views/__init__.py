# Import views agar terdaftar
from .category import (  # noqa: F401
    list_categories,
    create_category,
    get_category,
    update_category,
    delete_category,
    list_books_of_category,
)
from .book import (  # noqa: F401
    list_books,
    create_book,
    get_book,
    update_book,
    delete_book,
)
