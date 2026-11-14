# SEN401 Inventory App – Configuration Status Accounting

A small Python inventory application used for SEN 401 Lab 3
(Software Configuration Status Accounting and Auditing).

## Project structure

```
SEN401_Inventory_CSA/
├── app.py             # Entry point: prints inventory report and total stock value
├── inventory.py       # Data module: items (item_name, quantity, price)
├── utils/
│   ├── __init__.py
│   └── helpers.py     # highest_stock_item(), lowest_stock_item()
├── requirements.txt   # Python dependencies (none – standard library only)
├── changelog.txt      # Generated Git change log (added during CSA)
└── README.md
```

## How to run

```bash
python app.py
```
