# Day 5 - Task 8: Require Positive Decorator

from functools import wraps

def require_positive(func):
    @wraps(func)
    def wrapper(*args, **kwargs):

        all_values = list(args) + list(kwargs.values())

        if not all(
            isinstance(value, (int, float))
            and not isinstance(value, bool)
            and value > 0
            for value in all_values
        ):
            print("Error: All arguments must be positive numbers.")
            return None

        return func(*args, **kwargs)

    return wrapper

@require_positive
def divide(a, b):
    return a / b

print("Valid Division:")
print(divide(20, 5))

print("\nInvalid Division:")
print(divide(20, -5))

print("\nZero Argument:")
print(divide(20, 0))
