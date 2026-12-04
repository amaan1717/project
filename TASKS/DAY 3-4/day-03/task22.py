# Task 22: Create Dictionary Using zip()

keys = ["name", "age", "city", "language"]
values = ["Arshil", 22, "YOUR_CITY", "Python"]

student = dict(zip(keys, values))

student["course"] = "BCA"

print("Student Dictionary:")
print(student)
