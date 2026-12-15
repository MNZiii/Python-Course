secret_number = 13

while True:
    guess = int(input("Guess the number: "))

    if guess < secret_number:
        print("Too Low")
    elif guess > secret_number:
        print("Too High")
    else:
        print("Correct!")
        break
