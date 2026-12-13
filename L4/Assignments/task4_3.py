password = input("Enter password: ")

if len(password) < 8:
    print("Password is short")
elif password.isdigit():
    print("Password contains only numbers")
elif " " in password:
    print("Password contains spaces")
else:
    print("Password is valid")
