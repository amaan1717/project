# Task 21: Remove Dictionary Entries Safely

employees = {
    "Arshil": "IT",
    "Rahul": "HR",
    "Aman": "Finance",
    "Riya": "Marketing"
}

# Remove an employee using pop() safely.
removed = employees.pop("Rahul", None)
print("Removed Employee:", removed)

# Remove a key using del only if it exists.
key_to_remove = "Aman"

if key_to_remove in employees:
    del employees[key_to_remove]
    print("Deleted Employee:", key_to_remove)
else:
    print("Employee not found:", key_to_remove)

# Verify missing-key cases.
missing = employees.pop("John", None)
print("Missing Employee Result:", missing)

key_to_remove = "John"

if key_to_remove in employees:
    del employees[key_to_remove]
else:
    print("Cannot delete; key does not exist:", key_to_remove)

print("Updated Employees:", employees)
