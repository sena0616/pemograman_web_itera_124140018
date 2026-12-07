import transaction
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config

from ..models import get_database_url, get_session_factory, get_tm_session
from ..models.product import Product


def main():
    config_uri = 'development.ini'
    setup_logging(config_uri)
    settings = get_appsettings(config_uri)
    settings['sqlalchemy.url'] = get_database_url()

    engine = engine_from_config(settings, 'sqlalchemy.')
    session_factory = get_session_factory(engine)

    with transaction.manager:
        dbsession = get_tm_session(session_factory, transaction.manager)
        rows = [
            ('Laptop Premium', 'High performance laptop', 1299.99, 'LP1001', 15),
            ('Smartphone Pro', 'Latest model smartphone', 899.99, 'SP2002', 40),
            ('Wireless Mouse', 'Mouse nirkabel ergonomis', 19.99, 'WM3003', 120),
            ('Mechanical Keyboard', 'Keyboard mekanik RGB', 79.5, 'KB4004', 60),
            ('USB-C Hub', 'Hub 7-in-1', 34.0, 'HB5005', 75),
            ('Noise Cancelling Headphone', 'Headphone ANC', 249.0, 'HP6006', 25),
            ('Webcam HD', 'Webcam 1080p', 45.9, 'WC7007', 0),
        ]
        seed_products = [
            Product(name=n, description=d, price=p, sku=k, stock=st, is_active=True)
            for n, d, p, k, st in rows
        ]
        for item in seed_products:
            existing = dbsession.query(Product).filter_by(sku=item.sku).first()
            if existing is None:
                dbsession.add(item)
            else:
                existing.stock = item.stock  # sinkronkan stok setelah migrasi 'stock'


if __name__ == '__main__':
    main()
