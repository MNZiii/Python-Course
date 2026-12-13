price = int(input("Enter purchase amount: "))

if price >= 1000000:
    shipping = 0
elif price >= 500000:
    shipping = 30000
else:
    shipping = 60000

print("Shipping cost:", shipping)
