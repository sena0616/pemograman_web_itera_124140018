from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound

from ..services.errors import ServiceError


def get_id(request) -> int:
    return int(request.matchdict['id'])


def load_json(request, schema):
    """Baca body JSON lalu validasi dengan schema Marshmallow (400 jika gagal)."""
    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})
    if not isinstance(payload, dict):
        raise HTTPBadRequest(json={'errors': {'body': ['JSON object expected']}})
    try:
        return schema.load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})


def service_error_to_http(err: ServiceError):
    """Terjemahkan ServiceError ke respons HTTP JSON sesuai status-nya."""
    from pyramid.httpexceptions import HTTPConflict
    cls = HTTPConflict if err.status == 409 else HTTPBadRequest
    return cls(json=err.to_dict())


def not_found():
    return HTTPNotFound()
