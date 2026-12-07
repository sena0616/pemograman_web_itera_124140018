from marshmallow import Schema, fields, validate

from .category import CategorySummarySchema

ISBN_REGEX = r'^[0-9][0-9\-]{9,19}$'
MAX_INT = 2147483647


class BookSchema(Schema):
    """Validasi & serialisasi buku."""
    id = fields.Integer(dump_only=True)
    title = fields.String(required=True, validate=validate.Length(min=2, max=150))
    author = fields.String(required=True, validate=validate.Length(min=2, max=100))
    isbn = fields.String(
        required=True,
        validate=validate.Regexp(
            ISBN_REGEX, error='ISBN harus 10-20 karakter berupa angka/tanda hubung'
        ),
    )
    price = fields.Float(required=True, validate=validate.Range(min=0.01))
    stock = fields.Integer(load_default=0, validate=validate.Range(min=0))
    is_active = fields.Boolean()
    category_id = fields.Integer(
        required=True, validate=validate.Range(min=1, max=MAX_INT)
    )
    category = fields.Nested(CategorySummarySchema, dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class BookCreateSchema(BookSchema):
    """Schema pembuatan buku."""
    pass


class BookUpdateSchema(Schema):
    """Update parsial buku (isbn tidak boleh diubah)."""
    title = fields.String(validate=validate.Length(min=2, max=150))
    author = fields.String(validate=validate.Length(min=2, max=100))
    price = fields.Float(validate=validate.Range(min=0.01))
    stock = fields.Integer(validate=validate.Range(min=0))
    is_active = fields.Boolean()
    category_id = fields.Integer(validate=validate.Range(min=1, max=MAX_INT))
