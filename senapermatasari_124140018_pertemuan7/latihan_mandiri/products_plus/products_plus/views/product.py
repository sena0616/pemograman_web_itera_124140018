from marshmallow import ValidationError
from pyramid.view import view_config
from pyramid.httpexceptions import (
    HTTPBadRequest,
    HTTPConflict,
    HTTPNoContent,
    HTTPNotFound,
)

from ..services.product import ProductService
from ..schemas.product import (
    ProductSchema,
    ProductCreateSchema,
    ProductUpdateSchema,
)


def _query_number(request, name, cast, default=None):
    """Baca query string bertipe angka; 400 jika formatnya salah."""
    raw = request.params.get(name)
    if raw is None or raw == '':
        return default
    try:
        return cast(raw)
    except ValueError:
        raise HTTPBadRequest(json={'errors': {name: ['Invalid number']}})


@view_config(route_name='api_v1.products', request_method='GET', renderer='json')
def get_products(request):
    """Daftar produk aktif dengan pencarian, filter harga, sort, dan pagination.

    Query string: q, min_price, max_price, sort (name|price|created_at|stock,
    awalan '-' = menurun), page, per_page.
    """
    items, meta = ProductService.search_products(
        request.dbsession,
        q=request.params.get('q'),
        min_price=_query_number(request, 'min_price', float),
        max_price=_query_number(request, 'max_price', float),
        sort=request.params.get('sort', 'id'),
        page=_query_number(request, 'page', int, 1),
        per_page=_query_number(request, 'per_page', int, 10),
    )
    return {'data': ProductSchema(many=True).dump(items), 'meta': meta}


@view_config(route_name='api_v1.products', request_method='POST', renderer='json')
def create_product(request):
    """Create a new product."""
    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})

    schema = ProductCreateSchema()
    try:
        product_data = schema.load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    # Check if SKU already exists
    if ProductService.get_product_by_sku(request.dbsession, product_data['sku']):
        raise HTTPBadRequest(
            json={'errors': {'sku': ['Product with this SKU already exists']}}
        )

    product = ProductService.create_product(request.dbsession, product_data)
    request.response.status = 201
    return ProductSchema().dump(product)


@view_config(route_name='api_v1.product', request_method='GET', renderer='json')
def get_product(request):
    """Get product by ID."""
    product_id = int(request.matchdict['id'])
    product = ProductService.get_product_by_id(request.dbsession, product_id)
    if not product or not product.is_active:
        raise HTTPNotFound()
    return ProductSchema().dump(product)


@view_config(route_name='api_v1.product', request_method='PUT', renderer='json')
def update_product(request):
    """Update existing product."""
    product_id = int(request.matchdict['id'])
    product = ProductService.get_product_by_id(request.dbsession, product_id)
    if not product or not product.is_active:
        raise HTTPNotFound()

    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})

    schema = ProductUpdateSchema()
    try:
        update_data = schema.load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    updated_product = ProductService.update_product(
        request.dbsession,
        product,
        update_data,
    )
    return ProductSchema().dump(updated_product)


@view_config(route_name='api_v1.product', request_method='DELETE')
def delete_product(request):
    """Soft delete a product."""
    product_id = int(request.matchdict['id'])
    product = ProductService.get_product_by_id(request.dbsession, product_id)
    if not product or not product.is_active:
        raise HTTPNotFound()

    ProductService.delete_product(request.dbsession, product)
    return HTTPNoContent()


@view_config(route_name='api_v1.product_restore', request_method='POST', renderer='json')
def restore_product(request):
    """Aktifkan kembali produk yang sudah di-soft-delete."""
    product_id = int(request.matchdict['id'])
    product = ProductService.get_product_by_id(request.dbsession, product_id)
    if not product:
        raise HTTPNotFound()
    if product.is_active:
        raise HTTPConflict(json={'errors': {'product': ['Product is already active']}})
    product = ProductService.restore_product(request.dbsession, product)
    return ProductSchema().dump(product)
