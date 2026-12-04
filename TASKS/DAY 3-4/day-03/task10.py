# Task 10: Tuple and Product Record

product = ("Laptop", 55000, 2)

print("Original Product:", product)

try:
    product[1] = 60000
except TypeError as error:
    print("Error:", error)

# Tuples are immutable, so create a new tuple to update.
updated_product = (product[0], 60000, product[2])

print("Updated Product:", updated_product)
