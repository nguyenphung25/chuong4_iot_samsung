# Slides 28–29 – readline(), readlines(), read()
from pathlib import Path

file_path = Path(__file__).with_name("test.txt")

with file_path.open("r", encoding="utf-8") as file:
    print("readline() method")
    print(file.readline())
    print(file.readline())

with file_path.open("r", encoding="utf-8") as file:
    print("readlines() method")
    lines = file.readlines()
    for line in lines:
        print(line.strip())

with file_path.open("r", encoding="utf-8") as file:
    print("read() method")
    data = file.read()
    print(data)
