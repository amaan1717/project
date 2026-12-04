# Day 12 - Task 3: Check Installed Packages

import subprocess
import sys

print("Installed Packages in Current Python Environment:")

subprocess.run(
    [sys.executable, "-m", "pip", "list"],
    check=True
)
