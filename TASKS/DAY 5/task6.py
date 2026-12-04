# Day 5 - Task 6: Recursive Sum

def calculate_sum(n):
    if n <= 0:
        return 0

    return n + calculate_sum(n - 1)

number = 10

result = calculate_sum(number)

print("Number:", number)
print("Sum from 1 to", number, ":", result)
