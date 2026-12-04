# Day 5 - Task 5: Find Largest Number Using reduce()

from functools import reduce

numbers = [45, 78, 23, 90, 56, 89, 34, 100, 67]

largest = reduce(
    lambda a, b: a if a > b else b,
    numbers
)

print("Numbers:", numbers)
print("Largest Number:", largest)
