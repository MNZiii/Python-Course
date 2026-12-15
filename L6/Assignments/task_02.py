def reverse_count(start, end):
    result = []
    for i in range(start, end - 1, -1):
        result.append(i)
    return result

print(reverse_count(20, 1))
