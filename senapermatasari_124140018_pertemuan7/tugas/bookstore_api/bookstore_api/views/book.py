from pyramid.httpexceptions import HTTPBadRequest, HTTPNoContent
from pyramid.view import view_config

from ..schemas.book import BookCreateSchema, BookSchema, BookUpdateSchema
from ..services.book import BookService
from ..services.errors import ServiceError
from .utils import get_id, load_json, not_found, service_error_to_http


def _get_book_or_404(request):
    book = BookService.get_by_id(request.dbsession, get_id(request))
    if book is None:
        raise not_found()
    return book


@view_config(route_name='api_v1.books', request_method='GET', renderer='json')
def list_books(request):
    """Daftar buku aktif; opsional filter ?category_id=<id>."""
    category_id = None
    raw = request.params.get('category_id')
    if raw is not None:
        try:
            category_id = int(raw)
        except ValueError:
            raise HTTPBadRequest(
                json={'errors': {'category_id': ['Must be an integer']}}
            )
    books = BookService.get_all(request.dbsession, category_id=category_id)
    return BookSchema(many=True).dump(books)


@view_config(route_name='api_v1.books', request_method='POST', renderer='json')
def create_book(request):
    data = load_json(request, BookCreateSchema())
    try:
        book = BookService.create(request.dbsession, data)
    except ServiceError as err:
        raise service_error_to_http(err)
    request.response.status = 201
    return BookSchema().dump(book)


@view_config(route_name='api_v1.book', request_method='GET', renderer='json')
def get_book(request):
    return BookSchema().dump(_get_book_or_404(request))


@view_config(route_name='api_v1.book', request_method='PUT', renderer='json')
def update_book(request):
    book = _get_book_or_404(request)
    data = load_json(request, BookUpdateSchema())
    try:
        book = BookService.update(request.dbsession, book, data)
    except ServiceError as err:
        raise service_error_to_http(err)
    return BookSchema().dump(book)


@view_config(route_name='api_v1.book', request_method='DELETE')
def delete_book(request):
    book = _get_book_or_404(request)
    BookService.delete(request.dbsession, book)
    return HTTPNoContent()
