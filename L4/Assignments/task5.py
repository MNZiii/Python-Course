users = ["Ali", "Sara", "Maryam"]

username = input("Enter username: ")
password = input("Enter password: ")

if username in users:
    if password == "python123":
        print("Welcome")
    else:
        print("Wrong password")
else:
    print("User not found")
