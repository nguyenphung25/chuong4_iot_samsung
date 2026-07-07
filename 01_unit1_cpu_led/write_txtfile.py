# Slide 25 – Write lines to test.txt
from pathlib import Path

file_path = Path(__file__).with_name("test.txt")
with file_path.open("w", encoding="utf-8") as file:
    for i in range(1, 7):
        data = f"Line {i}\n"
        file.write(data)

print(f"Written: {file_path}")
