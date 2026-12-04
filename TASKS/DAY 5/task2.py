# Day 5 - Task 2: Default Arguments

def apply_discount(price, percent=10):
    discount = price * percent / 100
    final_price = price - discount

    print("Original Price:", price)
    print("Discount:", percent, "%")
    print("Final Price:", final_price)

print("First Call:")
apply_discount(1000)

print("\nSecond Call:")
apply_discount(1000, percent=20)
