# utils/helpers.py
# Helper functions for the inventory.

from inventory import Item


def highest_stock_item(item_list: list[Item]) -> Item | None:
    if not item_list:
        return None
    return max(item_list, key=lambda item: item.quantity)


def lowest_stock_item(item_list: list[Item]) -> Item | None:
    if not item_list:
        return None
    return min(item_list, key=lambda item: item.quantity)
