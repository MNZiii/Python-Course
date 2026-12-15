def get_valid_number():
    number = int(input("Enter a number: "))

    while number < 1 or number > 100:
        number = int(input("Enter a number between 1 and 100: "))

    return number

print(get_valid_number())
