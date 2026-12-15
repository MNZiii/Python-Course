total = 0

for i in range(10):
    number = int(input("Enter number: "))

    if number == 0:
        break

    total += number

print(total)
