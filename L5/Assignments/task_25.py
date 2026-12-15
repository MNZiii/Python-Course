users = []

while True:
    print("===== User Management =====")
    print("1. Add User")
    print("2. Show Users")
    print("3. Search User")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter username: ")
        users.append(name)

    elif choice == 2:
        for user in users:
            print(user)

    elif choice == 3:
        search = input("Enter username: ")

        if search in users:
            print("User found")
        else:
            print("User not found")

    elif choice == 4:
        break

    else:
        print("Invalid Choice")
