# Day 12 - Task 5: Export Package Configuration

import subprocess
import sys
from pathlib import Path

folder = Path(__file__).resolve().parent

result = subprocess.run(
    [sys.executable, "-m", "pip", "freeze"],
    capture_output=True,
    text=True,
    check=True
)

output_file = folder / "my_packages.txt"

output_file.write_text(
    result.stdout,
    encoding="utf-8"
)

print("Package configuration exported successfully!")
print("File:", output_file)
print("\nInstalled Packages:")
print(result.stdout)
