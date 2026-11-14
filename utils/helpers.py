"""
utils/helpers.py
----------------
Helper functions for finding the highest and lowest stocked items,
and for formatting money values.
"""

from inventory import CURRENCY_SYMBOL, Item


def highest_stock_item(item_list: list[Item]) -> Item | None:
    """Return the item with the most units in stock, or None if empty."""
    if not item_list:
        return None
    return max(item_list, key=lambda item: item.quantity)


def lowest_stock_item(item_list: list[Item]) -> Item | None:
    """Return the item with the fewest units in stock, or None if empty."""
    if not item_list:
        return None
    return min(item_list, key=lambda item: item.quantity)


def format_money(amount: float) -> str:
    """Format an amount as Naira with thousands separators, e.g. N4,085,000.00."""
    return f"{CURRENCY_SYMBOL}{amount:,.2f}"
