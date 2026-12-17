import random

random.seed(42)

players = ["Ali", "Sara", "Reza", "Amir", "Neda"]

random.shuffle(players)

scores = {}

print("===== Dice Tournament =====")

for player in players:
    dice = []

    for i in range(3):
        dice.append(random.randint(1, 6))

    total = sum(dice)
    scores[player] = total

    print(f"{player}: {dice} -> Score: {total}")

highest_score = max(scores.values())

winners = []

for player in scores:
    if scores[player] == highest_score:
        winners.append(player)

winner = random.choice(winners)

prize = random.uniform(100, 500)

if random.random() < 0.10:
    prize = prize * 2
    print("The winner's prize was doubled!")

lucky_player = random.choice(players)

lucky_prize = random.choices(
    ["Bronze", "Silver", "Gold"],
    weights=[70, 25, 5],
    k=1
)

temperature = random.gauss(25, 2)

print("Winner:", winner)
print("Winner's prize: $", round(prize, 2))
print("Lucky player:", lucky_player)
print("Lucky prize:", lucky_prize[0])
print("Competition temperature:", round(temperature, 2))
