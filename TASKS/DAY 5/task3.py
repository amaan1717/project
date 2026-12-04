# Day 5 - Task 3: Celsius to Fahrenheit Using map()

celsius = [0, 10, 20, 30, 40, 50]

fahrenheit = list(
    map(lambda c: (c * 9/5) + 32, celsius)
)

print("Celsius Temperatures:", celsius)
print("Fahrenheit Temperatures:", fahrenheit)
