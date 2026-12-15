def sum_until_zero_conditional():
    total = 0
    num = int(input("Enter a number: "))

    while num != 0:
        total += num
        num = int(input("Enter a number: "))

    return total


def sum_until_zero_break():
    total = 0

    while True:
        num = int(input("Enter a number: "))

        if num == 0:
            break

        total += num

    return total


print(sum_until_zero_conditional())
print(sum_until_zero_break())
