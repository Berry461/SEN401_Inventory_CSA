# utils/helpers.py
# Helper functions for the inventory.


def highest_stock_item(item_list):
    # FIX (corrective): an empty list used to raise IndexError.
    if not item_list:
        return None
    best = item_list[0]
    for item in item_list:
        if item["quantity"] > best["quantity"]:
            best = item
    return best


def lowest_stock_item(item_list):
    # FIX (corrective): an empty list used to raise IndexError.
    if not item_list:
        return None
    worst = item_list[0]
    for item in item_list:
        if item["quantity"] < worst["quantity"]:
            worst = item
    return worst
