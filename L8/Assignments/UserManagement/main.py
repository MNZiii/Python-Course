from messages import welcome
from users.registration import register
from reports.report import show_report

if __name__ == "__main__":
    welcome()

    username = input("Username: ")
    password = input("Password: ")

    status = register(username, password)

    if len(username) >= 4:
        print("Username: Valid")
    else:
        print("Username: Invalid")

    if len(password) >= 8:
        print("Password: Valid")
    else:
        print("Password: Invalid")

    show_report(username, status)
