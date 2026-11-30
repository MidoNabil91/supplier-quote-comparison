# Supplier Quote Comparison

A lightweight Python CLI tool built to streamline procurement quote evaluations. It calculates the total cost including delivery (`unit_price * quantity + delivery_cost`) for multiple supplier quotes, ranks them from lowest to highest cost, and identifies both the most cost-effective and fastest delivery options.

## Features

* **Total Cost Calculation:** Computes total cost per supplier based on required quantity and delivery charges.
* **Cost Ranking:** Automatically sorts quotes from cheapest to most expensive.
* **Best Option Highlights:** Identifies the lowest-cost supplier and the shortest lead-time supplier.

## How to Run

1. Make sure Python 3 is installed on your machine.
2. Run the script from your terminal:

```bash
python supplier_quote_comparison.py
```

## Example Output (Quantity: 20)

```text
Supplier C: 52.000 KWD
Supplier A: 55.000 KWD
Supplier B: 58.000 KWD
Fastest supplier: Supplier B | Days: 1
Cheapest supplier: Supplier C | 52.000 KWD
```

## About Me

**Mohamed Nabel** · Procurement Administrator  
[GitHub](https://github.com/MidoNabil91) · [LinkedIn](https://www.linkedin.com/in/mohamed-abdeldayem-b80174a5/)