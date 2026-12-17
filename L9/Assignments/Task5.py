import os

folder_path = "series"

videos = []
subtitles = []

for filename in os.listdir(folder_path):
    full_path = os.path.join(folder_path, filename)

    if not os.path.isfile(full_path):
        continue

    name, extension = os.path.splitext(filename)
    extension = extension.lower()

    if extension == ".mkv" or extension == ".mp4":
        videos.append(name)

    elif extension == ".srt":
        subtitles.append(name)

videos = sorted(videos)
subtitles = sorted(subtitles)

ready = []
missing_subtitle = []
missing_video = []

for video in videos:
    if video in subtitles:
        ready.append(video)
    else:
        missing_subtitle.append(video)

for subtitle in subtitles:
    if subtitle not in videos:
        missing_video.append(subtitle)

with open("check.txt", "w", encoding="utf-8") as file:
    file.write("Ready: " + ", ".join(ready) + "\n")
    file.write("Missing subtitle: " + ", ".join(missing_subtitle) + "\n")
    file.write("Missing video: " + ", ".join(missing_video) + "\n")

print("Ready:", ready)
print("Missing subtitle:", missing_subtitle)
print("Missing video:", missing_video)
