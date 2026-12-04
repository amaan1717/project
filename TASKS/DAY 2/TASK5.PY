# Day 2 - Task 5: Type Casting Practice

height_cm = "175"
weight_kg = "68.5"

# Convert strings into numeric values
height_cm = int(height_cm)
weight_kg = float(weight_kg)

# Convert height from centimeters to meters
height_m = height_cm / 100

# Calculate BMI
bmi = weight_kg / (height_m * height_m)

print("Height:", height_cm, "cm")
print("Weight:", weight_kg, "kg")
print("Height in Meters:", height_m)
print("BMI:", round(bmi, 2))