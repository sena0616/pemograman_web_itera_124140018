class ServiceError(Exception):
    """Error aturan bisnis yang diterjemahkan view menjadi respons HTTP."""
    status = 400

    def __init__(self, message, field='_'):
        super().__init__(message)
        self.message = message
        self.field = field

    def to_dict(self):
        return {'errors': {self.field: [self.message]}}


class DuplicateError(ServiceError):
    status = 400


class InvalidReferenceError(ServiceError):
    status = 400


class ConflictError(ServiceError):
    status = 409
