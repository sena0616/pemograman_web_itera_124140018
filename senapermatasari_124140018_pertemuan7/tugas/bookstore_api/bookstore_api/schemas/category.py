from marshmallow import Schema, fields, validate


class CategorySchema(Schema):
    """Validasi & serialisasi kategori."""
    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=2, max=100))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    is_active = fields.Boolean()
    book_count = fields.Method('get_book_count', dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    def get_book_count(self, obj):
        """Jumlah buku aktif pada kategori ini."""
        return sum(1 for book in obj.books if book.is_active)


class CategorySummarySchema(Schema):
    """Ringkasan kategori untuk di-nest di dalam respons buku."""
    id = fields.Integer()
    name = fields.String()


class CategoryUpdateSchema(Schema):
    """Update parsial kategori."""
    name = fields.String(validate=validate.Length(min=2, max=100))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    is_active = fields.Boolean()
