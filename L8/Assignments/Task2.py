def calculate_average(scores: list) -> float:
    """Calculate average score."""
    if not scores:
        raise ValueError("Scores list is empty.")

    for score in scores:
        if not isinstance(score, (int, float)):
            raise TypeError("Scores must be numbers.")

        if score < 0 or score > 20:
            raise ValueError("Invalid score.")

    return sum(scores) / len(scores)


def get_statistics(scores: list) -> tuple:
    """Calculate highest, lowest and average scores."""
    average = calculate_average(scores)
    return max(scores), min(scores), average


def check_status(average: float, passing_score: int = 10) -> str:
    """Check student status."""
    if average >= passing_score:
        return "Passed"
    return "Failed"


scores = [18, 15, 20, 12, 15]

try:
    highest, lowest, average = get_statistics(scores)
    status = check_status(average)

except (TypeError, ValueError) as error:
    print("Error:", error)

else:
    print("Highest score:", highest)
    print("Lowest score:", lowest)
    print("Average:", average)
    print("Status:", status)

finally:
    print("Analysis finished.")
