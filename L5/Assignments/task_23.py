password = "admin123"
attempts = 3

while attempts > 0:
    user_password = input("Enter password: ")

    if user_password == password:
        print("Access Granted")
        break
    else:
        attempts -= 1
        print("Remaining attempts:", attempts)

if attempts == 0:
    print("Account Locked")
