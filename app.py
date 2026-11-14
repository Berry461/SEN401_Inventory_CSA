# app.py
# Main script: reads the inventory and calculates the total stock value.
# Perfective maintenance: formatted table with per-item value, Naira
# currency formatting, and a clear low-stock section.

from inventory import get_items, low_stock_items, total_stock_value
from utils.helpers import highest_stock_item, lowest_stock_item


def main() -> None:
    items = get_items()

    print("=" * 60)
    print(f"{'INVENTORY REPORT':^60}")
    print("=" * 60)
    if not items:
        print("No items in inventory.")
        return

    print(f"{'Item':<14}{'Qty':>6}{'Unit Price':>18}{'Stock Value':>20}")
    print("-" * 60)
    for item in items:
        value = item.quantity * item.price
        print(f"{item.item_name:<14}{item.quantity:>6}"
              f"{'N' + format(item.price, ',.2f'):>18}"
              f"{'N' + format(value, ',.2f'):>20}")
    print("-" * 60)
    print(f"{'TOTAL STOCK VALUE':<38}{'N' + format(total_stock_value(items), ',.2f'):>22}")
    print("=" * 60)

    high = highest_stock_item(items)
    low = lowest_stock_item(items)
    print(f"Highest stock item : {high.item_name} ({high.quantity} units)")
    print(f"Lowest stock item  : {low.item_name} ({low.quantity} units)")

    alerts = low_stock_items(items)
    print()
    print("LOW STOCK ALERTS (below 10 units):")
    if alerts:
        for item in alerts:
            print(f"  ! {item.item_name}: only {item.quantity} left - reorder")
    else:
        print("  None")


if __name__ == "__main__":
    main()
