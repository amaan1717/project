# Task 9: Student Marks Statistics

def calculate_marks(marks):
    lowest = min(marks)
    highest = max(marks)
    average = sum(marks) / len(marks)

    return lowest, highest, average

student_marks = [78, 85, 92, 67, 88]

lowest, highest, average = calculate_marks(student_marks)

print("Lowest Mark:", lowest)
print("Highest Mark:", highest)
print("Average Mark:", round(average, 2))
