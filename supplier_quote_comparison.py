#!/usr/bin/env python3
"""
Supplier Quote Comparison CLI Tool

Evaluates and ranks supplier quotations based on total landed cost
(unit price * quantity + delivery cost) and highlights the most
cost-effective and fastest delivery options.

Author: Mohamed Nabel (mohamednabel91)
Version: 1.3.2
"""
import math
import os
from datetime import datetime

from openpyxl import Workbook
from openpyxl.styles import Font

sample_quotes = [
    {"supplier": "Supplier A", "unit_price": 2.500, "delivery_cost": 5.000, "lead_time_days": 3},
    {"supplier": "Supplier B", "unit_price": 2.400, "delivery_cost": 10.000, "lead_time_days": 1},
    {"supplier": "Supplier C", "unit_price": 2.600, "delivery_cost": 0.000, "lead_time_days": 5},
]


def calculate_total(quote, qty):
    return (quote['unit_price'] * qty) + quote['delivery_cost']


def export_to_excel(sorted_quotes, qty):
    wb = Workbook()
    ws = wb.active
    ws.title = "Supplier Quotes"

    ws["A1"] = "Supplier Quote Comparison Report"
    ws["A1"].font = Font(size=14, bold=True)

    ws["A2"] = "Requested Quantity"
    ws["A2"].font = Font(bold=True)
    ws["B2"] = qty

    headers = [
        "Rank",
        "Supplier",
        "Unit Price",
        "Delivery Cost",
        "Lead Time (Days)",
        "Total Cost"
    ]

    header_font = Font(bold=True)

    for col, header in enumerate(headers, start=1):
        cell = ws.cell(row=4, column=col, value=header)
        cell.font = header_font

    start_row = 5
    for rank, quote in enumerate(sorted_quotes, start=1):
        row = start_row + rank - 1

        ws.cell(row=row, column=1, value=rank)
        ws.cell(row=row, column=2, value=quote["supplier"])
        ws.cell(row=row, column=3, value=quote["unit_price"])
        ws.cell(row=row, column=4, value=quote["delivery_cost"])
        ws.cell(row=row, column=5, value=quote["lead_time_days"])

        ws.cell(row=row, column=6, value=f"=(C{row}*$B$2)+D{row}")

    end_row = start_row + len(sorted_quotes) - 1

    lowest_row = end_row + 2
    ws.cell(row=lowest_row, column=2, value="Lowest Total Cost").font = Font(bold=True)
    ws.cell(row=lowest_row, column=6, value=f"=MIN(F{start_row}:F{end_row})").font = Font(bold=True)

    savings_row = lowest_row + 1
    ws.cell(row=savings_row, column=2, value="Max Savings vs. Highest").font = Font(bold=True)
    ws.cell(
        row=savings_row,
        column=6,
        value=f"=MAX(F{start_row}:F{end_row})-MIN(F{start_row}:F{end_row})"
    ).font = Font(bold=True)

    for column in ws.columns:
        max_length = 0
        column_letter = column[0].column_letter

        for cell in column:
            try:
                if cell.value is not None:
                    max_length = max(max_length, len(str(cell.value)))
            except (TypeError, AttributeError):
                pass

        ws.column_dimensions[column_letter].width = min(max_length + 3, 30)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"quote_comparison_{timestamp}.xlsx"

    wb.save(filename)

    try:
        os.startfile(filename)
    except AttributeError:
        print(f"Open the file manually: {filename}")

    print(f"\n✅ Excel report saved: {filename}")


def get_custom_quotes():
    custom_quotes = []
    while True:
        try:
            supplier_count = int(input("How many suppliers do you want to compare? (min 2): "))
            if supplier_count < 2:
                print("Please enter at least 2 suppliers to compare!")
                continue
            break
        except ValueError:
            print("Please enter a valid whole number!")

    for i in range(1, supplier_count + 1):
        print(f"\n--- Supplier #{i} Details ---")

        while True:
            name = input("Supplier Name: ").strip()
            if name:
                break
            print("Supplier name cannot be empty!")

        while True:
            try:
                unit_price = float(input("Unit Price (KWD): "))
                if not math.isfinite(unit_price) or unit_price <= 0:
                    print("Enter a valid unit price greater than 0!")
                    continue
                break
            except ValueError:
                print("Please enter a valid price!")

        while True:
            try:
                delivery_cost = float(input("Delivery Cost (KWD) [0 if free]: "))
                if not math.isfinite(delivery_cost) or delivery_cost < 0:
                    print("Enter a valid delivery cost of 0 or more!")
                    continue
                break
            except ValueError:
                print("Please enter a valid delivery cost!")

        while True:
            try:
                lead_time = int(input("Lead Time (Days): "))
                if lead_time <= 0:
                    print("Lead time must be at least 1 day!")
                    continue
                break
            except ValueError:
                print("Please enter a valid number of days!")

        custom_quotes.append({
            "supplier": name,
            "unit_price": unit_price,
            "delivery_cost": delivery_cost,
            "lead_time_days": lead_time
        })

    return custom_quotes


print("=" * 68)
print("🛒 SUPPLIER QUOTE COMPARISON TOOL (v1.3.2)")
print("=" * 68)

while True:
    while True:
        mode = input("\nChoose mode: (1) Sample Quotes  |  (2) Enter New Quotes: ").strip()
        if mode == "1":
            quotes = [q.copy() for q in sample_quotes]
            print("\n✅ Loaded sample supplier quotes.")
            break
        elif mode == "2":
            quotes = get_custom_quotes()
            print("\n✅ Custom supplier quotes loaded!")
            break
        else:
            print("Please enter 1 or 2!")

    while True:
        try:
            qty = int(input("\nPlease enter Quantity you need to check: "))
            if qty <= 0:
                print("Quantity must be greater than 0!")
                continue
        except ValueError:
            print("Please enter the right quantity!")
            continue

        for quote in quotes:
            quote["total_cost"] = calculate_total(quote, qty)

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

        change_suppliers = False
        while True:
            decision_make = input(
                "Press (0) for new quantity | (m) to change suppliers | (e) to exit | (x) to export to Excel: "
            ).strip().lower()

            if decision_make == "x":
                export_to_excel(sorted_quotes, qty)
                continue
            elif decision_make in ("0", "m", "e"):
                break
            else:
                print("Please press (0), (m), (e), or (x)!")

        if decision_make == "e":
            print("👋 Thanks for using my app! 🎉")
            raise SystemExit
        elif decision_make == "m":
            change_suppliers = True
            break

        if change_suppliers:
            break