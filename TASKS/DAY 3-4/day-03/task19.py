# Task 19: Sort Products by Price

products = {
    "Laptop": 55000,
    "Mobile": 25000,
    "Tablet": 30000,
    "Keyboard": 1500,
    "Monitor": 12000
}

sorted_products = dict(
    sorted(products.items(), key=lambda item: item[1], reverse=True)
)

print("Products Sorted by Price:")
print(sorted_products)
