def square_numbers(numbers):
    result = []

    for num in numbers:
        result.append(num ** 2)

    return result

print(square_numbers([2, 4, 6, 8, 10]))
