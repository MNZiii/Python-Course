password = input("Enter password: ")

if len(password) < 8:
    print("Password is short")

    if password.isdigit():
        print("Password contains only numbers")

        if " " in password:
            print("Password contains spaces")
