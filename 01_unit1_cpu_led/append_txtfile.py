# Slide 26 – Append lines to test.txt
from pathlib import Path

file_path = Path(__file__).with_name("test.txt")
with file_path.open("a", encoding="utf-8") as file:
    for i in range(9, 11):
        data = f"Added Line {i}!\n"
        file.write(data)

print(f"Appended: {file_path}")
