def filter_students_by_grade(students, min_grade):
    result = []

    for name, grade in students:
        if grade >= min_grade:
            result.append(name)

    return result

students = [
    ("Ali", 18),
    ("Sara", 12),
    ("Reza", 9),
    ("Mina", 20),
    ("Nima", 14)
]

print(filter_students_by_grade(students, 15))
