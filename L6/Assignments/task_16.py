def analyze_students(students):
    all_info = []
    failed_students = []
    total = 0
    highest_score = -1
    top_student = ""
    above_average = []

    for name, age, score in students:
        all_info.append((name, age, score))
        total += score

        if score < 10:
            failed_students.append(name)

        if score > highest_score:
            highest_score = score
            top_student = name

    average = total / len(students)

    for name, age, score in students:
        if score > average:
            above_average.append(name)

    return all_info, failed_students, average, top_student, above_average

students = [
    ("Ali", 22, 18),
    ("Sara", 20, 15),
    ("Reza", 23, 9),
    ("Mina", 21, 20),
    ("Nima", 19, 12),
    ("Amir", 24, 7)
]

print(analyze_students(students))
