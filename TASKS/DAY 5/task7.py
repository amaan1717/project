# Day 5 - Task 7: Timer Decorator

import time

def timer(func):
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()

        result = func(*args, **kwargs)

        end_time = time.perf_counter()

        print("Execution Time:", round(end_time - start_time, 6), "seconds")

        return result

    return wrapper

@timer
def calculate_total():
    total = sum(range(1, 1000001))
    return total

result = calculate_total()

print("Sum from 1 to 1000000:", result)
