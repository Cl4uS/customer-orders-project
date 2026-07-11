"""Shared constants for the customer intelligence application."""

REQUIRED_COLUMNS = ("customer", "product", "price", "category")
OPTIONAL_COLUMNS = ("order_id", "order_date", "quantity", "region")
CANONICAL_COLUMNS = REQUIRED_COLUMNS + OPTIONAL_COLUMNS

COLUMN_ALIASES = {
    "customer": "customer",
    "customer_name": "customer",
    "name": "customer",
    "product": "product",
    "product_name": "product",
    "item": "product",
    "price": "price",
    "unit_price": "price",
    "amount": "price",
    "category": "category",
    "product_category": "category",
    "order_id": "order_id",
    "id": "order_id",
    "order_date": "order_date",
    "date": "order_date",
    "quantity": "quantity",
    "qty": "quantity",
    "region": "region",
}

DEFAULT_HIGH_VALUE_THRESHOLD = 100.0
DEFAULT_MODERATE_THRESHOLD = 50.0
