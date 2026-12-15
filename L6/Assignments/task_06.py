def calculate_scores(scores):
    total = 0

    for score in scores:
        total += score

    average = total / len(scores)
    return total, average

print(calculate_scores([15, 18, 12, 20, 16, 14, 19]))
