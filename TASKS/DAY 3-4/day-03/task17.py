# Task 17: Merge Dictionaries Using **

default_settings = {
    "theme": "light",
    "language": "English",
    "notifications": True
}

user_settings = {
    "theme": "dark",
    "language": "Hindi"
}

merged_settings = {**default_settings, **user_settings}

print("Default Settings:", default_settings)
print("User Settings:", user_settings)
print("Merged Settings:", merged_settings)
