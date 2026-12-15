def user_management_menu(users):
    while True:
        print("1. Add User")
        print("2. Show Users")
        print("3. Search User")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Enter username: ")
            users.append(name)

        elif choice == "2":
            print(users)

        elif choice == "3":
            name = input("Enter username to search: ")

            if name in users:
                print("User found")
            else:
                print("User not found")

        elif choice == "4":
            break

        else:
            print("Invalid Choice")

    return users


print(user_management_menu([]))
