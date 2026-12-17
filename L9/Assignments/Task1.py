import os

print("Current path:", os.getcwd())

event_name = input("Enter event name: ")

while event_name == "":
    event_name = input("Enter event name: ")
