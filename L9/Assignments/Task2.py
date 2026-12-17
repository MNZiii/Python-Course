
import os

current_path = os.getcwd()
downloads_path = os.path.join(current_path, "downloads")

files = os.listdir(downloads_path)

extensions = {}
total = 0

for name in files:
    full_path = os.path.join(downloads_path, name)

    if os.path.isfile(full_path):
        base_name, extension = os.path.splitext(name)

        if extension == "":
            extension = "no_extension"
        else:
            extension = extension.lower()

        if extension not in extensions:
            extensions[extension] = 0

        extensions[extension] += 1
        total += 1

report_path = os.path.join(current_path, "report.txt")

with open(report_path, "w", encoding="utf-8") as report:
    for extension, count in extensions.items():
        report.write(f"{extension} = {count}\n")

    report.write(f"total = {total}\n")

print("===== File Report =====")

for extension, count in extensions.items():
    print(extension, "=", count)

print("total =", total)
print("Report saved successfully!")
