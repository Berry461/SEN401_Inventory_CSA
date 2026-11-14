# inventory.py
# Data module: holds the list of items in stock.
# Adaptive maintenance: Python 3.12 type hints (list[...], "X | None"),
# a validated dataclass for items, and a new low-stock alert feature.

from dataclasses import dataclass


@dataclass
class Item:
    item_name: str
    quantity: int
    price: float

    def __post_init__(self) -> None:
        if not self.item_name:
            raise ValueError("item_name must not be empty")
        if self.quantity < 0:
            raise ValueError(f"quantity cannot be negative: {self.quantity}")
        if self.price < 0:
            raise ValueError(f"price cannot be negative: {self.price}")


items: list[Item] = [
    Item("Laptop", 5, 450000),
    Item("Mouse", 40, 7500),
    Item("Keyboard", 25, 15000),
    Item("Monitor", 8, 120000),
    Item("USB Cable", 100, 2000),
]


def get_items() -> list[Item]:
    return items


def total_stock_value(item_list: list[Item]) -> float:
    total = 0.0
    for item in item_list:
        total += item.quantity * item.price
    return total


def low_stock_items(item_list: list[Item], threshold: int = 10) -> list[Item]:
    # NEW FEATURE: items that need re-ordering.
    return [item for item in item_list if item.quantity < threshold]
