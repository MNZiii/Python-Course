
with open("guests.txt", "w", encoding="utf-8") as file:
    file.write("Sara\n")
    file.write("Ali\n")
    file.write("\n")
    file.write("  Sara  \n")
    file.write("Nima\n")

guests = []
seen = []
duplicates = 0
empty_lines = 0

with open("guests.txt", "r", encoding="utf-8") as file:
    for line in file:
        name = line.strip()

        if name == "":
            empty_lines += 1
            continue

        if name in seen:
            duplicates += 1
        else:
            seen.append(name)
            guests.append(name)

with open("final.txt", "w", encoding="utf-8") as file:
    for name in guests:
        file.write(name + "\n")

print("===== Guest Report =====")
print("Final guests:", len(guests))
print("Duplicates:", duplicates)
print("Empty lines:", empty_lines)
