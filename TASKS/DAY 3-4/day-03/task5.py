# Task 5: Sort Students by Marks

students = [
    ("Riya", 88),
    ("Aman", 95),
    ("Sara", 72),
    ("Rahul", 85),
    ("Arshil", 98)
]

students.sort(key=lambda student: student[1], reverse=True)

print("Students Sorted by Marks:")
for name, marks in students:
    print(name, "-", marks)
