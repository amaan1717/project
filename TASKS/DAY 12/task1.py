# Day 12 - Task 1: Create Virtual Environment

import subprocess
import sys
from pathlib import Path

folder = Path(__file__).resolve().parent
env_path = folder / "test_env"

if env_path.exists():
    print("Virtual environment already exists.")
else:
    subprocess.run(
        [sys.executable, "-m", "venv", str(env_path)],
        check=True
    )
    print("Virtual environment created successfully!")

print("Environment Location:", env_path)
