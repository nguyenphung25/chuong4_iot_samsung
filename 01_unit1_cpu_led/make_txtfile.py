# Slide 24 – Create test.txt
from pathlib import Path

file_path = Path(__file__).with_name("test.txt")
with file_path.open("w", encoding="utf-8"):
    pass

print(f"Created: {file_path}")
