def login_conditional(correct_password):
    password = input("Enter password: ")

    while password != correct_password:
        password = input("Enter password: ")

    return True


def login_break(correct_password):
    while True:
        password = input("Enter password: ")

        if password == correct_password:
            break

    return True


if login_conditional("python123"):
    print("Login Successful")

if login_break("python123"):
    print("Login Successful")
