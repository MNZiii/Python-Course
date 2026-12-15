products = [
    ("Laptop", 50000, 2),
    ("Mouse", 800, 3),
    ("Keyboard", 1500, 2),
    ("Monitor", 12000, 1)
]

total = 0

for name, price, quantity in products:
    product_total = price * quantity
    print(name, product_total)
    total += product_total

print(total)
