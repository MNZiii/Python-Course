number = int(input("Enter a number between 1 and 100: "))

while number < 1 or number > 100:
    number = int(input("Enter a valid number: "))

print(number)
