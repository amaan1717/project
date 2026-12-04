# Task 20: Nested Dictionary Class Roster

class_roster = {
    "student1": {
        "name": "Arshil",
        "marks": [85, 90, 88]
    },
    "student2": {
        "name": "Rahul",
        "marks": [75, 80, 82]
    },
    "student3": {
        "name": "Riya",
        "marks": [92, 95, 89]
    }
}

for student in class_roster.values():
    name = student["name"]
    marks = student["marks"]
    average = sum(marks) / len(marks)

    print(name, "- Average Marks:", round(average, 2))
