import transaction
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config

from ..models import get_database_url, get_session_factory, get_tm_session
from ..models.book import Book
from ..models.category import Category

SEED = {
    'Programming': ('Buku pemrograman dan rekayasa perangkat lunak', [
        ('Clean Code', 'Robert C. Martin', '9780132350884', 45.5, 12),
        ('Fluent Python', 'Luciano Ramalho', '9781492056355', 59.9, 8),
    ]),
    'Fiction': ('Novel dan cerita fiksi', [
        ('Laskar Pelangi', 'Andrea Hirata', '9789793062792', 8.75, 30),
        ('Bumi Manusia', 'Pramoedya Ananta Toer', '9789799731234', 9.5, 20),
    ]),
    'Science': ('Sains populer', [
        ('A Brief History of Time', 'Stephen Hawking', '9780553380163', 15.0, 5),
    ]),
}


def main():
    config_uri = 'development.ini'
    setup_logging(config_uri)
    settings = get_appsettings(config_uri)
    settings['sqlalchemy.url'] = get_database_url()

    engine = engine_from_config(settings, 'sqlalchemy.')
    session_factory = get_session_factory(engine)

    with transaction.manager:
        dbsession = get_tm_session(session_factory, transaction.manager)
        for cat_name, (desc, books) in SEED.items():
            category = dbsession.query(Category).filter_by(name=cat_name).first()
            if not category:
                category = Category(name=cat_name, description=desc)
                dbsession.add(category)
                dbsession.flush()
            for title, author, isbn, price, stock in books:
                if not dbsession.query(Book).filter_by(isbn=isbn).first():
                    dbsession.add(Book(
                        title=title, author=author, isbn=isbn,
                        price=price, stock=stock, category_id=category.id,
                    ))


if __name__ == '__main__':
    main()
