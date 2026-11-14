# utils/helpers.py
# Helper functions for the inventory.


def highest_stock_item(item_list):
    best = item_list[0]
    for item in item_list:
        if item["quantity"] > best["quantity"]:
            best = item
    return best


def lowest_stock_item(item_list):
    worst = item_list[0]
    for item in item_list:
        if item["quantity"] < worst["quantity"]:
            worst = item
    return worst
