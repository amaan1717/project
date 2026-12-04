# Day 17 - Task 5: Infinite Natural Number Generator

def natural_numbers():

    number = 1

    while True:
        yield number
        number += 1


numbers = natural_numbers()

print("First 8 Natural Numbers:")

for i in range(8):
    print(next(numbers))\n