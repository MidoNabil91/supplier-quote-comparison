# Supplier Quote Comparison

A lightweight Python CLI tool built to streamline procurement quote evaluations. It calculates the total cost including delivery (`unit_price * quantity + delivery_cost`) for multiple supplier quotes, ranks them from lowest to highest cost, and identifies both the most cost-effective and fastest delivery options.

## Features

* **Total Cost Calculation:** Computes total cost per supplier based on required quantity and delivery charges.
* **Cost Ranking:** Automatically sorts quotes from cheapest to most expensive.
* **Best Option Highlights:** Identifies the lowest-cost supplier and the shortest lead-time supplier.
* **Interactive CLI Mode:** Prompts for dynamic order quantities with input validation.
* **Savings Calculation:** Computes maximum cost savings between the lowest and highest quotes.

## How to Run

1. Make sure Python 3 is installed on your machine.
2. Run the script from your terminal:

```bash
python supplier_quote_comparison.py
```

## Example Output (Quantity: 20)

```text
====================================================================
📊 QUOTATION COMPARISON SUMMARY (Requested Qty: 200)
====================================================================
Rank  Supplier       Unit Price   Delivery    Days   Total Cost
--------------------------------------------------------------------
#1    Supplier B     2.400        10.000      1      490.000 KWD
#2    Supplier A     2.500        5.000       3      505.000 KWD
#3    Supplier C     2.600        0.000       5      520.000 KWD
--------------------------------------------------------------------
💰 Best Price   : Supplier B (490.000 KWD)
⚡ Fastest Lead : Supplier B (1 day(s))
📉 Max Savings  : 30.000 KWD (vs. Supplier C)
====================================================================
```

## About Me

**Mohamed Nabel** · Procurement Administrator  
[GitHub](https://github.com/MidoNabil91) · [LinkedIn](https://www.linkedin.com/in/mohamed-abdeldayem-b80174a5/)
