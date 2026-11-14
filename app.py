"""
app.py
------
Entry point for the Inventory App. Prints a formatted inventory report
with per-item stock value, the total stock value and low-stock alerts.

Run with:  python app.py
"""

from inventory import (
    LOW_STOCK_THRESHOLD,
    Item,
    get_items,
    low_stock_items,
    total_stock_value,
)
from utils.helpers import format_money, highest_stock_item, lowest_stock_item

LINE_WIDTH = 60


def print_header() -> None:
    """Print the report title."""
    print("=" * LINE_WIDTH)
    print(f"{'INVENTORY REPORT':^{LINE_WIDTH}}")
    print("=" * LINE_WIDTH)


def print_item_table(items: list[Item]) -> None:
    """Print one row per item with quantity, unit price and stock value."""
    print(f"{'Item':<14}{'Qty':>6}{'Unit Price':>18}{'Stock Value':>20}")
    print("-" * LINE_WIDTH)
    for item in items:
        print(f"{item.item_name:<14}{item.quantity:>6}"
              f"{format_money(item.price):>18}{format_money(item.stock_value):>20}")
    print("-" * LINE_WIDTH)
    print(f"{'TOTAL STOCK VALUE':<38}{format_money(total_stock_value(items)):>22}")
    print("=" * LINE_WIDTH)


def print_summary(items: list[Item]) -> None:
    """Print the highest/lowest stocked items and low-stock alerts."""
    high = highest_stock_item(items)
    low = lowest_stock_item(items)
    print(f"Highest stock item : {high.item_name} ({high.quantity} units)")
    print(f"Lowest stock item  : {low.item_name} ({low.quantity} units)")

    print()
    print(f"LOW STOCK ALERTS (below {LOW_STOCK_THRESHOLD} units):")
    alerts = low_stock_items(items)
    if not alerts:
        print("  None")
    for item in alerts:
        print(f"  ! {item.item_name}: only {item.quantity} left - reorder")


def main() -> None:
    """Load the inventory and print the full report."""
    items = get_items()
    print_header()
    if not items:
        print("No items in inventory.")
        return
    print_item_table(items)
    print_summary(items)


if __name__ == "__main__":
    main()
