# Lesson 2 - Task 2.7
# Ask for two numbers a and b. Predict, then print: (a + b) ** 2 / (a - b) and a + b ** 2 / a - b,
# both with 3 decimals.

a = float(input("a: "))
b = float(input("b: "))

# Prediction with a = 5, b = 3:
#   (5 + 3) ** 2 / (5 - 3) = 64 / 2 = 32.000
#   5 + 3 ** 2 / 5 - 3     = 5 + 9 / 5 - 3 = 5 + 1.8 - 3 = 3.800
first = (a + b) ** 2 / (a - b)
second = a + b ** 2 / a - b     # first **, then /, then + and -

print(f"(a + b) ** 2 / (a - b) = {first:.3f}")
print(f"a + b ** 2 / a - b     = {second:.3f}")
