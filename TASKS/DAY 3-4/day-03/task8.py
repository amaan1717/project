# Task 8: To-Do List Manager

tasks = []

def add_task(task):
    tasks.append(task)

def remove_task(task):
    if task in tasks:
        tasks.remove(task)
        print("Removed:", task)
    else:
        print("Task not found:", task)

def show_tasks():
    print("\nCurrent To-Do List:")
    for task in tasks:
        print("-", task)

add_task("Complete Python Practice")
add_task("Learn Functions")
add_task("Practice Lists")
add_task("Complete Internship Work")
add_task("Revise Python Topics")

show_tasks()

remove_task("Learn Functions")
remove_task("Revise Python Topics")

show_tasks()
