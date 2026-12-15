def analyze_even_numbers(numbers):
    even_list = []

    for num in numbers:
        if num % 2 == 0:
            even_list.append(num)

    return even_list, len(even_list)

print(analyze_even_numbers([12, 7, 25, 18, 3, 40, 11, 8]))
