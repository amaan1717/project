# Day 12 - Task 6: Deactivate and Delete Virtual Environment

import shutil
import sys
from pathlib import Path

folder = Path(__file__).resolve().parent
env_path = folder / "test_env"

if sys.prefix != sys.base_prefix:
    print("You are currently inside a virtual environment.")
    print("First execute: deactivate")
    print("Then run this script again.")

elif env_path.exists():
    shutil.rmtree(env_path)
    print("Virtual environment deleted successfully!")

else:
    print("test_env folder does not exist.")
