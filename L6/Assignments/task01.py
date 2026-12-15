def odd_numbers(start, end):
    result = []
    for i in range(start, end + 1):
        if i % 2 != 0:
            result.append(i)
    return result

print(odd_numbers(10, 50))
