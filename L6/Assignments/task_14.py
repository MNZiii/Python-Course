def calculate_cart(products):
    result = []
    total = 0

    for name, price, count in products:
        product_total = price * count
        result.append((name, product_total))
        total += product_total

    return result, total

products = [
    ("Laptop", 50000, 2),
    ("Mouse", 800, 3),
    ("Keyboard", 1500, 2),
    ("Monitor", 12000, 1)
]

print(calculate_cart(products))
