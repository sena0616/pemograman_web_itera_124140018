import math
from typing import List, Optional, Tuple

from sqlalchemy import or_

from ..models.product import Product

SORTABLE = {
    'name': Product.name,
    'price': Product.price,
    'created_at': Product.created_at,
    'stock': Product.stock,
}
MAX_PER_PAGE = 100


class ProductService:
    """Service for product operations."""

    @staticmethod
    def get_all_products(dbsession) -> List[Product]:
        """Get all active products."""
        return dbsession.query(Product).filter(Product.is_active == True).all()

    @staticmethod
    def search_products(
        dbsession,
        q: Optional[str] = None,
        min_price: Optional[float] = None,
        max_price: Optional[float] = None,
        sort: str = 'id',
        page: int = 1,
        per_page: int = 10,
    ) -> Tuple[List[Product], dict]:
        """Cari/filter/urutkan produk aktif dengan pagination.

        sort: nama kolom (name, price, created_at, stock); awalan '-' = menurun.
        Mengembalikan (items, meta).
        """
        query = dbsession.query(Product).filter(Product.is_active == True)
        if q:
            pattern = f'%{q}%'
            query = query.filter(
                or_(Product.name.ilike(pattern), Product.sku.ilike(pattern))
            )
        if min_price is not None:
            query = query.filter(Product.price >= min_price)
        if max_price is not None:
            query = query.filter(Product.price <= max_price)

        descending = sort.startswith('-')
        column = SORTABLE.get(sort.lstrip('-'), Product.id)
        query = query.order_by(column.desc() if descending else column.asc(), Product.id)

        per_page = max(1, min(per_page, MAX_PER_PAGE))
        page = max(1, page)
        total = query.count()
        items = query.limit(per_page).offset((page - 1) * per_page).all()
        meta = {
            'page': page,
            'per_page': per_page,
            'total': total,
            'pages': math.ceil(total / per_page) if total else 0,
        }
        return items, meta

    @staticmethod
    def get_product_by_id(dbsession, product_id: int) -> Optional[Product]:
        """Get product by ID."""
        return dbsession.get(Product, product_id)

    @staticmethod
    def get_product_by_sku(dbsession, sku: str) -> Optional[Product]:
        """Get product by SKU."""
        return dbsession.query(Product).filter(Product.sku == sku).first()

    @staticmethod
    def create_product(dbsession, product_data: dict) -> Product:
        """Create a new product."""
        product = Product(**product_data)
        dbsession.add(product)
        dbsession.flush()
        return product

    @staticmethod
    def update_product(dbsession, product: Product, update_data: dict) -> Product:
        """Update existing product."""
        for field, value in update_data.items():
            setattr(product, field, value)
        dbsession.add(product)
        dbsession.flush()
        return product

    @staticmethod
    def delete_product(dbsession, product: Product) -> None:
        """Soft delete a product."""
        product.is_active = False
        dbsession.add(product)
        dbsession.flush()

    @staticmethod
    def restore_product(dbsession, product: Product) -> Product:
        """Batalkan soft delete."""
        product.is_active = True
        dbsession.add(product)
        dbsession.flush()
        return product
