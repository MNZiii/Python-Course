def guess_number_conditional(secret_number):
    guess = int(input("Guess the number: "))
    count = 1

    while guess != secret_number:
        if guess < secret_number:
            print("Too Low")
        else:
            print("Too High")

        guess = int(input("Guess again: "))
        count += 1

    print("Correct!")
    return count


def guess_number_break(secret_number):
    count = 0

    while True:
        guess = int(input("Guess the number: "))
        count += 1

        if guess < secret_number:
            print("Too Low")
        elif guess > secret_number:
            print("Too High")
        else:
            print("Correct!")
            break

    return count


print(guess_number_conditional(13))
print(guess_number_break(13))
