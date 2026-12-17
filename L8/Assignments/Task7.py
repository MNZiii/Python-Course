from datetime import datetime, date, timedelta
import time

try:
    username = input("Username: ")

    activation_text = input("Activation date (YYYY-MM-DD): ")
    duration = int(input("Subscription duration: "))

    activation_date = datetime.strptime(
        activation_text, "%Y-%m-%d"
    ).date()

    today = date.today()

    expiration_date = activation_date + timedelta(days=duration)

    elapsed_days = (today - activation_date).days
    remaining_days = (expiration_date - today).days

    if activation_date > today:
        status = "Not Started"
    elif remaining_days <= 0:
        status = "Expired"
    elif remaining_days <= 7:
        status = "Expiring Soon"
    else:
        status = "Active"

    print("Preparing final report...")

    for i in range(3, 0, -1):
        print(i)
        time.sleep(1)

    print("===== Subscription Management =====")
    print("Username:", username)
    print("Current date:", today.strftime("%Y/%m/%d"))
    print("Activation date:", activation_date.strftime("%Y/%m/%d"))
    print("Expiration date:", expiration_date.strftime("%Y/%m/%d"))
    print("Subscription duration:", duration, "days")
    print("Elapsed days:", elapsed_days)
    print("Remaining days:", remaining_days)
    print("Status:", status)
    print("Expiration year:", expiration_date.year)
    print("Expiration month:", expiration_date.month)
    print("Expiration day:", expiration_date.day)

except ValueError:
    print("Error: Invalid input.")
