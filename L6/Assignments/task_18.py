def custom_range(start, stop, step):
    result = []
    i = start

    while i < stop:
        result.append(i)
        i += step

    return result

print(custom_range(2, 15, 3))
