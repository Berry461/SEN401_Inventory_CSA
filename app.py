# app.py
# Main script: reads the inventory and calculates the total stock value.

from inventory import get_items, low_stock_items, total_stock_value
from utils.helpers import highest_stock_item, lowest_stock_item


def main() -> None:
    items = get_items()

    print("Inventory Report")
    print("----------------")
    if not items:
        print("No items in inventory.")
        return

    for item in items:
        print(item.item_name, "-", item.quantity, "units @", item.price)

    print()
    print("Total stock value:", total_stock_value(items))

    high = highest_stock_item(items)
    print("Highest stock item:", high.item_name, high.quantity)

    low = lowest_stock_item(items)
    print("Lowest stock item:", low.item_name, low.quantity)

    print("Low stock (below 10):", [item.item_name for item in low_stock_items(items)])


if __name__ == "__main__":
    main()
