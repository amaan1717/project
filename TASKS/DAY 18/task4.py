# Day 18 - Task 4: Only Positive Decorator

from functools import wraps


def only_positive(func):

    @wraps(func)
    def wrapper(a, b):

        if a < 0 or b < 0:
            print("Negative input not allowed")
            return None

        return func(a, b)

    return wrapper


@only_positive
def add(a, b):
    return a + b


print("Positive Input:")
print(add(10, 20))

print("\nNegative Input:")
print(add(-5, 10))
