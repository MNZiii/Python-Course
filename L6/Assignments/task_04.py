def multiplication_table(number):
    result = []
    for i in range(1, 11):
        result.append(f"{number} x {i} = {number * i}")
    return result

print(multiplication_table(7))
