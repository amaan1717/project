# Task 1: Product Prices Above Average

prices = [120, 250, 80, 450, 300, 150, 500, 220, 350, 180]

average = sum(prices) / len(prices)
result = [price for price in prices if price > average]

print("Product Prices:", prices)
print("Average Price:", average)
print("Above Average Prices:", result)
