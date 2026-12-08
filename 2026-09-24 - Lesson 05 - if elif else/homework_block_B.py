# Lesson 5 - Homework - Block B (intermediate, 3 tasks)

import math

# ---------------------------------------------------------------
# Question 1: BMI calculator with categories: underweight / normal / overweight / obese.
kg = float(input("Weight, kg: "))
m = float(input("Height, m: "))
bmi = kg / m ** 2
if bmi < 18.5:
    category = "underweight"
elif bmi < 25:
    category = "normal"
elif bmi < 30:
    category = "overweight"
else:
    category = "obese"
print(f"BMI {bmi:.1f}: {category}")

# ---------------------------------------------------------------
# Question 2: Electricity bill: first 100 kWh at 5.0, next 200 at 6.5, the rest at 8.0
# per kWh. Print the total.
kwh = float(input("kWh used: "))
if kwh <= 100:
    total = kwh * 5.0
elif kwh <= 300:
    total = 100 * 5.0 + (kwh - 100) * 6.5
else:
    total = 100 * 5.0 + 200 * 6.5 + (kwh - 300) * 8.0
print(f"Total: {total:,.2f}")

# ---------------------------------------------------------------
# Question 3: Quadratic equation ax² + bx + c = 0: use the discriminant to print
# two roots, one root or "no real roots" (math.sqrt).
a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
d = b ** 2 - 4 * a * c
if d > 0:
    x1 = (-b + math.sqrt(d)) / (2 * a)
    x2 = (-b - math.sqrt(d)) / (2 * a)
    print(f"Two roots: {x1:.3f} and {x2:.3f}")
elif d == 0:
    print(f"One root: {-b / (2 * a):.3f}")
else:
    print("no real roots")
