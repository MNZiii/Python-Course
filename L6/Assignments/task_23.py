def login_with_limit(correct_password, max_attempts):
    attempts = 0

    while True:
        password = input("Enter password: ")
        attempts += 1

        if password == correct_password:
            return True

        remaining = max_attempts - attempts
        print("Remaining attempts:", remaining)

        if attempts == max_attempts:
            return False


print(login_with_limit("admin123", 3))
