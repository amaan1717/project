# Task 16: Dictionary Comprehension

students = {
    "Arshil": 85,
    "Rahul": 70,
    "Aman": 92,
    "Riya": 78,
    "Sara": 65
}

result = {
    name: marks
    for name, marks in students.items()
    if marks > 75
}

print("Original Dictionary:", students)
print("Students Scoring Above 75:", result)
