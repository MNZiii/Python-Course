import os

print("Current path:", os.getcwd())

event_name = input("Enter event name: ")

while event_name == "":
    print("Event name cannot be empty!")
    event_name = input("Enter event name: ")

event_path = os.path.join(os.getcwd(), event_name)

if not os.path.exists(event_path):
    os.mkdir(event_path)

folders = ["raw", "edited", "delivery"]

for folder in folders:
    folder_path = os.path.join(event_path, folder)

    if not os.path.exists(folder_path):
        os.mkdir(folder_path)

customer_name = input("Enter customer name: ")

info_path = os.path.join(event_path, "info.txt")

try:
    with open(info_path, "x", encoding="utf-8") as file:
        file.write("name moshtari: " + customer_name)

except FileExistsError:
    print("Customer file already exists!")

print("Project created successfully!")
