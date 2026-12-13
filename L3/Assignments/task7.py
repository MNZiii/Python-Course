customer = input("Enter customer name: ")
product = input("Enter product name: ")
code = input("Enter product code: ")
price = float(input("Enter product price: "))
count = int(input("Enter order quantity: "))
discount = input("Enter discount code: ")

customer = customer.strip().title()
product = product.strip().title()

order = {
    "customer": customer,
    "product": product,
    "code": code,
    "price": price,
    "count": count
}

total = price * count

if discount.strip().upper() == "VIP":
    total = total - (total * 15 / 100)

print(order)
print("Total price:", total)

confirm = input("Confirm order? (yes/no): ")

if confirm.strip().lower() == "yes":
    print("Order Registered")
else:
    print("Order Cancelled")
