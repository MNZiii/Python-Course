def format_students(students):
    result = []

    for name, age in students:
        result.append(f"Name: {name}, Age: {age}")

    return result

students = [
    ("Ali", 22),
    ("Sara", 19),
    ("Reza", 25),
    ("Nima", 20),
    ("Mina", 23)
]

print(format_students(students))
