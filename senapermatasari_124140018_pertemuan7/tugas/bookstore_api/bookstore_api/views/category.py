from pyramid.httpexceptions import HTTPNoContent
from pyramid.view import view_config

from ..schemas.book import BookSchema
from ..schemas.category import CategorySchema, CategoryUpdateSchema
from ..services.book import BookService
from ..services.category import CategoryService
from ..services.errors import ServiceError
from .utils import get_id, load_json, not_found, service_error_to_http


def _get_category_or_404(request):
    category = CategoryService.get_by_id(request.dbsession, get_id(request))
    if category is None:
        raise not_found()
    return category


@view_config(route_name='api_v1.categories', request_method='GET', renderer='json')
def list_categories(request):
    categories = CategoryService.get_all(request.dbsession)
    return CategorySchema(many=True).dump(categories)


@view_config(route_name='api_v1.categories', request_method='POST', renderer='json')
def create_category(request):
    data = load_json(request, CategorySchema())
    try:
        category = CategoryService.create(request.dbsession, data)
    except ServiceError as err:
        raise service_error_to_http(err)
    request.response.status = 201
    return CategorySchema().dump(category)


@view_config(route_name='api_v1.category', request_method='GET', renderer='json')
def get_category(request):
    return CategorySchema().dump(_get_category_or_404(request))


@view_config(route_name='api_v1.category', request_method='PUT', renderer='json')
def update_category(request):
    category = _get_category_or_404(request)
    data = load_json(request, CategoryUpdateSchema())
    try:
        category = CategoryService.update(request.dbsession, category, data)
    except ServiceError as err:
        raise service_error_to_http(err)
    return CategorySchema().dump(category)


@view_config(route_name='api_v1.category', request_method='DELETE')
def delete_category(request):
    category = _get_category_or_404(request)
    try:
        CategoryService.delete(request.dbsession, category)
    except ServiceError as err:
        raise service_error_to_http(err)
    return HTTPNoContent()


@view_config(route_name='api_v1.category_books', request_method='GET', renderer='json')
def list_books_of_category(request):
    category = _get_category_or_404(request)
    books = BookService.get_all(request.dbsession, category_id=category.id)
    return BookSchema(many=True).dump(books)
