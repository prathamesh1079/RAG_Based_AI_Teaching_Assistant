import os
import subprocess

files = os.listdir("videos")

for file in files:
    if "Tutorial #" in file:
        parts = file.split(" - Tutorial #")
        file_name = parts[0].strip()
        tutorial_number = parts[1].split(".")[0].strip()

        # Remove "_ Sigma Web Development Course" if present
        file_name = file_name.replace("_ Sigma Web Development Course", "").strip()

        print(f"{tutorial_number} {file_name}")
        subprocess.run(["ffmpeg", "-i", f"videos/{file}", f"audios/{tutorial_number}_{file_name}.mp3"])