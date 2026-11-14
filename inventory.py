# inventory.py
# Data module: holds the list of items in stock.

items = [
    {"item_name": "Laptop", "quantity": 5, "price": 450000},
    {"item_name": "Mouse", "quantity": 40, "price": 7500},
    {"item_name": "Keyboard", "quantity": 25, "price": 15000},
    {"item_name": "Monitor", "quantity": 8, "price": 120000},
    {"item_name": "USB Cable", "quantity": 100, "price": 2000},
]


def get_items():
    return items


def total_stock_value(item_list):
    # FIX (corrective): the old code used "=" instead of "+=", so the total
    # was overwritten on every loop and only the LAST item was counted.
    total = 0
    for item in item_list:
        total += item["quantity"] * item["price"]
    return total
