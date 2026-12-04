# Task 4: Transpose a 3x3 Matrix

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

transpose = [
    [matrix[row][col] for row in range(3)]
    for col in range(3)
]

print("Original Matrix:")
for row in matrix:
    print(row)

print("Transposed Matrix:")
for row in transpose:
    print(row)
