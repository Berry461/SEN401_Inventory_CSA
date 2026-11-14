# app.py
# Main script: reads the inventory and calculates the total stock value.

from inventory import get_items, total_stock_value
from utils.helpers import highest_stock_item, lowest_stock_item


def main():
    items = get_items()

    print("Inventory Report")
    print("----------------")
    if not items:
        print("No items in inventory.")
        return

    for item in items:
        print(item["item_name"], "-", item["quantity"], "units @", item["price"])

    print()
    print("Total stock value:", total_stock_value(items))

    high = highest_stock_item(items)
    print("Highest stock item:", high["item_name"], high["quantity"])

    low = lowest_stock_item(items)
    print("Lowest stock item:", low["item_name"], low["quantity"])


if __name__ == "__main__":
    main()
