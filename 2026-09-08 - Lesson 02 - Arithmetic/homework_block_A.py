# Lesson 2 - Homework - Block A (basic, 5 tasks)

# ---------------------------------------------------------------
# Question 1: For a = 25, b = 4 print all seven operations with labels.
a = 25
b = 4
print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b}")
print(f"{a} // {b} = {a // b}")
print(f"{a} % {b} = {a % b}")
print(f"{a} ** {b} = {a ** b}")

# ---------------------------------------------------------------
# Question 2: Convert 100 000 seconds into days, hours, minutes and seconds with // and %.
total = 100_000
days = total // 86400          # 24 * 3600
rest = total % 86400
hours = rest // 3600
rest = rest % 3600
minutes = rest // 60
seconds = rest % 60
print(f"{total} s = {days} d {hours} h {minutes} min {seconds} s")

# ---------------------------------------------------------------
# Question 3: For the three-digit number 583 print the sum and the product of its digits.
n = 583
hundreds = n // 100
tens = n // 10 % 10
ones = n % 10
print(f"Sum of digits: {hundreds + tens + ones}")
print(f"Product of digits: {hundreds * tens * ones}")

# ---------------------------------------------------------------
# Question 4: Compute 2 ** 0.5 and print it with 1, 3 and 6 decimals.
root = 2 ** 0.5
print(f"{root:.1f}")
print(f"{root:.3f}")
print(f"{root:.6f}")

# ---------------------------------------------------------------
# Question 5: A rectangle 7.5 × 3.2: print area and perimeter with 2 decimals.
w = 7.5
h = 3.2
print(f"Area: {w * h:.2f}")
print(f"Perimeter: {2 * (w + h):.2f}")
