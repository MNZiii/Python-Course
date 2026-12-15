def find_number(numbers, target):
    for num in numbers:
        if num == target:
            return True

    return False

result = find_number([4, 9, 15, 23, 42, 56, 71], 23)

if result:
    print("Number found")
