def sum_until_zero(max_count):
    total = 0

    for i in range(max_count):
        num = int(input("Enter a number: "))

        if num == 0:
            break

        total += num

    return total

print(sum_until_zero(10))
