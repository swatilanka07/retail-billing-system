# Retail Billing System (Shopping Mart)

A menu-driven Python mini billing application. It lets shoppers browse a categorized store catalog, manage a cart, apply tiered discounts, validate their email address, and print a formatted receipt.

## Features

- **Categorized Inventory:** Nested dictionary covering 6 categories (Groceries, Bakery & Snacks, Dairy & Beverages, Fruits & Vegetables, Personal Care, and Household Items).
- **Interactive Shopping Cart:** Stores items as `(item_name, quantity, price)` tuples with loops to add items and remove or reduce quantities.
- **Tiered Discounts:** Automatically applies discounts based on the subtotal:
  - 20% off for ₹2,000 and above
  - 10% off for ₹1,000 – ₹1,999.99
  - 5% off for ₹500 – ₹999.99
  - No discount below ₹500
- **Email Validation:** Uses regular expressions (`re`) to validate the customer's email address before generating the receipt.
- **Formatted Receipt:** Displays itemized quantities, prices, subtotal, discount applied, and final total.

## Project Structure

```
retail-billing-system/
├── notebooks/
│   └── shopping_mart_billing_system.ipynb
├── src/
│   └── shopping_mart_billing_system.py
└── README.md
```

## Python Concepts Used

- Dictionaries, lists, and tuples
- `if` / `elif` / `else` decision-making statements
- `while` and `for` loops
- User-defined functions (`apply_discount`, `validate_email`, `print_bill`)
- String formatting and methods
- Regular expressions (`re.match`)
- Error handling with `try` / `except`

## How to Run

### Using the Jupyter Notebook
1. Open `notebooks/shopping_mart_billing_system.ipynb` in Jupyter Notebook, JupyterLab, or Google Colab.
2. Run the code cell and follow the interactive prompts in the console output.

### Using the Python Script
1. Run `python src/shopping_mart_billing_system.py` from the repository root.
2. Follow the interactive prompts in the terminal.
