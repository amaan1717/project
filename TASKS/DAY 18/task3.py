# Day 18 - Task 3: Count Function Calls

from functools import wraps


def count_calls(func):

    calls = 0

    @wraps(func)
    def wrapper(*args, **kwargs):
        nonlocal calls

        calls += 1

        print("Function called:", calls, "times")

        return func(*args, **kwargs)

    return wrapper


@count_calls
def display_menu():
    print("Displaying Menu")


display_menu()
display_menu()
display_menu()
