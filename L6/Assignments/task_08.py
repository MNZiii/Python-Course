def collect_numbers(count):
    numbers = []

    for i in range(count):
        num = int(input("Enter a number: "))
        numbers.append(num)

    return numbers

print(collect_numbers(3))
