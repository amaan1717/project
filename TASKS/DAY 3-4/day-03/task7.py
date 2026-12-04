# Task 7: Employee Details Using zip()

employees = ["Arshil", "Rahul", "Aman", "Riya", "Sara"]
salaries = [25000, 30000, 28000, 35000, 32000]

for name, salary in zip(employees, salaries):
    print("Employee:", name, "| Salary:", salary)
