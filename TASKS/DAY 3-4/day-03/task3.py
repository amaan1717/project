# Task 3: Remove Duplicates Without set()

numbers = [12, 45, 23, 12, 67, 45, 89, 34, 23,
           90, 56, 67, 78, 34, 100]

unique_numbers = []

for number in numbers:
    if number not in unique_numbers:
        unique_numbers.append(number)

print("Original List:", numbers)
print("Unique Values:", unique_numbers)
