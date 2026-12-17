import os

print("Current path:", os.getcwd())

event_name = input("Enter event name: ")

while event_name == "":
    print("Event name cannot be empty!")
    event_name = input("Enter event name: ")
