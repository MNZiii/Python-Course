users = [
    (1, "ali", "active"),
    (2, "sara", "inactive"),
    (3, "reza", "active"),
    (4, "mina", "inactive"),
    (5, "nima", "active")
]

search = input("Enter username: ")

found = False

for user_id, username, status in users:
    if username == search:
        print(user_id, status)
        found = True
        break

if not found:
    print("User not found")
