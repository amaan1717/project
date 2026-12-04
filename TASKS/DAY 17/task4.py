# Day 17 - Task 4: Generator Expression for Cubes

cubes = (number ** 3 for number in range(1, 6))

result = list(cubes)

print("First 5 cube values:")
print(result)\n