students = [
    ("Ali", 22, 18),
    ("Sara", 20, 15),
    ("Reza", 23, 9),
    ("Mina", 21, 20),
    ("Nima", 19, 12),
    ("Amir", 24, 7)
]

total = 0
highest = 0
highest_name = ""

for name, age, score in students:
    print(name, age, score)

    total += score

    if score < 10:
        print("Failed:", name)

    if score > highest:
        highest = score
        highest_name = name

average = total / len(students)

print("Average:", average)
print("Highest:", highest_name)

for name, age, score in students:
    if score > average:
        print(name)
