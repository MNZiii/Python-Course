def deposit(balance: int, amount: int) -> int:
    """Add money to the wallet."""
    if not isinstance(balance, (int, float)) or not isinstance(amount, (int, float)):
        raise TypeError("Values must be numbers.")

    if balance < 0 or amount <= 0:
        raise ValueError("Invalid amount or balance.")

    return balance + amount


def withdraw(balance: int, amount: int) -> int:
    """Withdraw money from the wallet."""
    if not isinstance(balance, (int, float)) or not isinstance(amount, (int, float)):
        raise TypeError("Values must be numbers.")

    if balance < 0 or amount <= 0:
        raise ValueError("Invalid amount or balance.")

    if amount > balance:
        raise ValueError("Insufficient balance.")

    return balance - amount


def transfer(balance: int, amount: int, fee: int = 500) -> tuple:
    """Transfer money with a transaction fee."""
    if not all(isinstance(x, (int, float)) for x in (balance, amount, fee)):
        raise TypeError("Values must be numbers.")

    if balance < 0 or amount <= 0 or fee < 0:
        raise ValueError("Invalid amount or balance.")

    total = amount + fee

    if total > balance:
        raise ValueError("Insufficient balance.")

    return balance - total, total


balance = 100000

try:
    print("Initial balance:", balance)

    amount = int(input("Transfer amount: "))

    new_balance, total = transfer(balance, amount)

    print("Transaction fee: 500")
    print("Total deduction:", total)
    print("Remaining balance:", new_balance)

    new_balance, total = transfer(balance, amount=10000, fee=1000)

except (TypeError, ValueError) as error:
    print("Error:", error)

else:
    print("Transaction successful.")

finally:
    print("Operation finished.")

balance = 100000


