# Task 6: Find Second Largest Number

numbers = [45, 78, 23, 90, 56, 89, 34, 100, 67]

largest = None
second_largest = None

for number in numbers:
    if largest is None or number > largest:
        second_largest = largest
        largest = number
    elif number != largest:
        if second_largest is None or number > second_largest:
            second_largest = number

print("Numbers:", numbers)
print("Largest:", largest)
print("Second Largest:", second_largest)
