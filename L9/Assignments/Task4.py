
player_name = input("Enter player name: ")

questions = []

with open("quiz.txt", "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()

        if line == "":
            continue

        question, answer = line.split("|", 1)
        questions.append((question, answer))

score = 0

for question, correct_answer in questions:
    print(question)

    player_answer = input("Your answer: ")

    if player_answer.strip().lower() == correct_answer.strip().lower():
        print("Correct!")
        score += 1
    else:
        print("Wrong!")
        print("Correct answer:", correct_answer)

print("Game Over!")
print("Player:", player_name)
print("Score:", score, "/", len(questions))

with open("scores.txt", "a", encoding="utf-8") as file:
    file.write(player_name + " | " + str(score) + "/" + str(len(questions)) + "\n")
