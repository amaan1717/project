# Task 18: Group Words Using setdefault()

words = [
    "apple", "ant", "banana", "ball",
    "cat", "car", "dog", "door"
]

grouped_words = {}

for word in words:
    first_letter = word[0]
    grouped_words.setdefault(first_letter, []).append(word)

print("Grouped Words:")
print(grouped_words)
