# Day 18 - Task 2: Shout Decorator

from functools import wraps
from contextlib import redirect_stdout
from io import StringIO


def shout(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        output = StringIO()

        with redirect_stdout(output):
            func(*args, **kwargs)

        for line in output.getvalue().splitlines():
            print(line.upper())

    return wrapper


@shout
def greet():
    print("hello world")


greet()
