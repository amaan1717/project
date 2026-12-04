# Day 5 - Task 4: Filter Usernames Using filter()

usernames = [
    "arshil",
    "riya",
    "rahul123",
    "aman",
    "mohammad",
    "sara_khan",
    "john"
]

valid_usernames = list(
    filter(lambda name: len(name) >= 6, usernames)
)

print("All Usernames:", usernames)
print("Valid Usernames:", valid_usernames)
