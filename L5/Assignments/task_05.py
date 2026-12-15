numbers = [12, 7, 25, 18, 3, 40, 11, 8]

even_numbers = []
count = 0

for i in numbers:
    if i % 2 == 0:
        print(i)
        count += 1
        even_numbers.append(i)

print(count)
print(even_numbers)
