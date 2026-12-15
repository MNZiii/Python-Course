def count_with_while(start, end):
    result = []
    i = start

    while i <= end:
        result.append(i)
        i += 1

    return result

print(count_with_while(1, 20))
