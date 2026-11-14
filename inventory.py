"""
inventory.py
------------
Data module for the Inventory App.

Defines the Item data model, the sample stock records, and the functions
used to calculate stock value and find low-stock items.

Maintenance history (v1.0):
    Corrective  - total_stock_value now adds every item (was overwriting).
    Adaptive    - Python 3.12 type hints, validated dataclass, low-stock feature.
    Perfective  - formatted report with per-item value (see app.py).
    Preventive  - refactored with constants, docstrings and comments.
"""

from dataclasses import dataclass

# Constants: kept in one place so business rules are easy to change.
LOW_STOCK_THRESHOLD: int = 10
CURRENCY_SYMBOL: str = "N"


@dataclass
class Item:
    """A single inventory item.

    Attributes:
        item_name: Name of the product (must not be empty).
        quantity: Number of units in stock (cannot be negative).
        price: Unit price in Naira (cannot be negative).
    """

    item_name: str
    quantity: int
    price: float

    def __post_init__(self) -> None:
        """Validate the item as soon as it is created."""
        if not self.item_name:
            raise ValueError("item_name must not be empty")
        if self.quantity < 0:
            raise ValueError(f"quantity cannot be negative: {self.quantity}")
        if self.price < 0:
            raise ValueError(f"price cannot be negative: {self.price}")

    @property
    def stock_value(self) -> float:
        """Return quantity x price for this item."""
        return self.quantity * self.price

    def is_low_stock(self, threshold: int = LOW_STOCK_THRESHOLD) -> bool:
        """Return True if the quantity is below the re-order threshold."""
        return self.quantity < threshold


# Sample data used by the demo application.
_ITEM_RECORDS: list[dict] = [
    {"item_name": "Laptop", "quantity": 5, "price": 450000},
    {"item_name": "Mouse", "quantity": 40, "price": 7500},
    {"item_name": "Keyboard", "quantity": 25, "price": 15000},
    {"item_name": "Monitor", "quantity": 8, "price": 120000},
    {"item_name": "USB Cable", "quantity": 100, "price": 2000},
]


def get_items() -> list[Item]:
    """Load the sample records and return them as validated Item objects."""
    return [Item(**record) for record in _ITEM_RECORDS]


def total_stock_value(item_list: list[Item]) -> float:
    """Return the combined stock value of all items (0.0 if empty)."""
    return sum(item.stock_value for item in item_list)


def low_stock_items(item_list: list[Item], threshold: int = LOW_STOCK_THRESHOLD) -> list[Item]:
    """Return the items whose quantity is below the threshold."""
    return [item for item in item_list if item.is_low_stock(threshold)]
