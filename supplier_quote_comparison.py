#!/usr/bin/env python3
"""
Supplier Quote Comparison CLI Tool

Evaluates and ranks supplier quotations based on total landed cost
(unit price * quantity + delivery cost) and highlights the most
cost-effective and fastest delivery options.

Author: Mohamed Nabel
Version: 1.1.0
"""

quotes = [
        {
        "supplier": "Supplier A",
        "unit_price": 2.500,
        "delivery_cost": 5.000,
        "lead_time_days": 3
        },
        {
        "supplier": "Supplier B",
        "unit_price": 2.400,
        "delivery_cost": 10.000,
        "lead_time_days": 1
        },
        {
        "supplier": "Supplier C",
        "unit_price": 2.600,
        "delivery_cost": 0.000,
        "lead_time_days": 5
        }
]

def calculate_total (quote, qty):
    return (quote['unit_price'] * qty) + quote['delivery_cost']

print("=" * 68)
print("🛒 SUPPLIER QUOTE COMPARISON TOOL (v1.1.0)")
print("=" * 68)

while True:
    try:
        qty = int(input("Please enter Quantity you need to check : "))
        if qty <= 0:
            print("Quantity must be greater than 0 !")
            continue
    except ValueError:
        print("Please enter the right quantity !")
        continue

    for quote in quotes:
        total_cost = calculate_total(quote, qty)
        quote["total_cost"] = total_cost

    sorted_quotes = sorted(quotes, key=lambda q: q['total_cost'])

    print("\n" + "=" * 68)
    print(f"📊 QUOTATION COMPARISON SUMMARY (Requested Qty: {qty})")
    print("=" * 68)
    print(f"{'Rank':<6}{'Supplier':<15}{'Unit Price':<13}{'Delivery':<12}{'Days':<7}{'Total Cost'}")
    print("-" * 68)

    for index, q in enumerate(sorted_quotes, start=1):
        print(
            f"#{index:<5}"
            f"{q['supplier']:<15}"
            f"{q['unit_price']:<13.3f}"
            f"{q['delivery_cost']:<12.3f}"
            f"{q['lead_time_days']:<7}"
            f"{q['total_cost']:.3f} KWD"
        )
    
    fastest = min(quotes, key=lambda q: q['lead_time_days'])

    cheapest = sorted_quotes[0]
    most_expensive = sorted_quotes[-1]
    
    savings = most_expensive['total_cost'] - cheapest['total_cost']

    print("-" * 68)
    print(f"💰 Best Price   : {cheapest['supplier']} ({cheapest['total_cost']:.3f} KWD)")
    print(f"⚡ Fastest Lead : {fastest['supplier']} ({fastest['lead_time_days']} day(s))")
    print(f"📉 Max Savings  : {savings:.3f} KWD (vs. {most_expensive['supplier']})")
    print("=" * 68 + "\n")

    
    while True:
        decision_make = input("If you need to calculate other quantity please press (0) or (e) to exit ! ").strip().lower()
        if decision_make in ("0", "e"):
            break
        print("please press (0) or (e) to exit ! ")

    if decision_make == "e":
        print("👋 thanks for using my app ! 🎉")
        break