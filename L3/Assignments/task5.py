student = {
    "name": "Ali",
    "age": 20,
    "city": "Tehran",
    "score": 17
}

print(student["name"])
print(student["score"])

student["age"] = 21

student["university"] = "UT"

student["city"] = "Shiraz"

print(student.get("phone", "Not Found"))

print(student.keys())

print(student.values())

print(student)
