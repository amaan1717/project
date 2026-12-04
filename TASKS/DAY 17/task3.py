# Day 17 - Task 3: Generator to Filter Positive Numbers

def filter_positive(numbers):

    for number in numbers:

        if number > 0:
            yield number


values = [3, -1, 7, -9, 0, 5, -2]

for value in filter_positive(values):
    print(value)\n