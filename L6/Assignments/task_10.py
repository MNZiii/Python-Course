def skip_multiples_of_three(start, end):
    result = []

    for i in range(start, end + 1):
        if i % 3 != 0:
            result.append(i)

    return result

print(skip_multiples_of_three(1, 30))
