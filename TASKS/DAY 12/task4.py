# Day 12 - Task 4: Install Colorama

import subprocess
import sys

print("Installing Colorama...")

subprocess.run(
    [sys.executable, "-m", "pip", "install", "colorama"],
    check=True
)

print("\nInstalling Requests for HTTP tasks...")

subprocess.run(
    [sys.executable, "-m", "pip", "install", "requests"],
    check=True
)

print("\nBoth libraries installed successfully!")
