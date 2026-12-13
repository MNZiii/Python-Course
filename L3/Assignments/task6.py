name = input("Enter product name: ")
price = float(input("Enter product price: "))
code = input("Enter discount code: ")

name = name.strip()
name = name.title()

if code.strip().upper() == "PYTHON20":
    final_price = price - (price * 20 / 100)
else:
    final_price = price

print("Product name:", name)
print("Final price:", final_price)
