from utils import welcome
from products.price import calculate_price
from payment.checkout import checkout

welcome("Ali")

price = 50000
quantity = 3
discount = 10

total = calculate_price(price, quantity)
final_price = checkout(price, quantity, discount)

print("Product price:", price)
print("Quantity:", quantity)
print("Total price:", total)
print("Discount:", str(discount) + "%")
print("Final price:", final_price)
