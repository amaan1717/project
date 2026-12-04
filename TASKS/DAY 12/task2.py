# Day 12 - Task 2: Virtual Environment Activation Commands

import platform

print("Virtual Environment: test_env")

if platform.system() == "Windows":
    print("\nPowerShell Activation Command:")
    print(r".\test_env\Scripts\Activate.ps1")

    print("\nCommand Prompt Activation Command:")
    print(r"test_env\Scripts\activate.bat")

else:
    print("\nLinux / macOS Activation Command:")
    print("source test_env/bin/activate")
