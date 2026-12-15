def search_user(users, username):
    for user_id, name, status in users:
        if name == username:
            return user_id, status

    return None

users = [
    (1, "ali", "active"),
    (2, "sara", "inactive"),
    (3, "reza", "active"),
    (4, "mina", "inactive"),
    (5, "nima", "active")
]

print(search_user(users, "sara"))
