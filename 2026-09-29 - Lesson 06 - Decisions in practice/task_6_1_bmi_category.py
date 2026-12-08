# Lesson 6 - Task 6.1 - BMI category
# Ask for weight (kg) and height (m), compute BMI = kg / m², print it with 1 decimal and the category:
# below 18.5 underweight · 18.5-24.9 normal · 25-29.9 overweight · 30+ obese.
# A height of 0 must print "Invalid height" instead of crashing.

weight = float(input("Weight, kg: "))
height = float(input("Height, m: "))

valid = height > 0
if not valid:
    print("Invalid height")

if valid:
    bmi = weight / height ** 2
    if bmi < 18.5:
        category = "underweight"
    elif bmi < 25:
        category = "normal"
    elif bmi < 30:
        category = "overweight"
    else:
        category = "obese"
    print(f"BMI: {bmi:.1f} ({category})")
