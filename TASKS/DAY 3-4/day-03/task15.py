# Task 15: Convert List into frozenset

def convert_to_frozenset(items):
    return frozenset(items)

# A frozenset is immutable and hashable, so it can be used as a dictionary key.
numbers = [10, 20, 30, 40, 20]

result = convert_to_frozenset(numbers)

print("Original List:", numbers)
print("Frozenset:", result)

data = {result: "Number Collection"}
print("Dictionary:", data)
