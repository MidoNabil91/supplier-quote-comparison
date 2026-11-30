qty = 20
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

for quote in quotes:
    total_cost = calculate_total(quote, qty)
    quote["total_cost"] = total_cost

sorted_quotes = sorted(quotes, key=lambda q: q['total_cost'])

for q in sorted_quotes:
    print(f"{q['supplier']}: {q['total_cost']:.3f} KWD")

fastest = min(quotes, key=lambda q: q['lead_time_days'])

print(f"supplier Name : {fastest['supplier']} | Days : {fastest['lead_time_days']}")

cheapest = sorted_quotes[0]
print(f"Cheapest supplier: {cheapest['supplier']} | {cheapest['total_cost']:.3f} KWD")
