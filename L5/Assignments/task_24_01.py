secret_number = 13

guess = int(input("Guess the number: "))

while guess != secret_number:
    if guess < secret_number:
        print("Too Low")
    else:
        print("Too High")

    guess = int(input("Guess again: "))

print("Correct!")
