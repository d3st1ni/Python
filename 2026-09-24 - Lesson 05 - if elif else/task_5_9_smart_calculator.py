# Lesson 5 - Task 5.9 (Mini-project) - "Smart Calculator"
# Upgrade your Lesson 4 calculator. Ask for a number, an operator (+ - * / // % **) and a second number,
# then print only the chosen operation. Division by zero must print a friendly message instead of
# crashing, and an unknown operator must be reported. Whole results are shown without .0.
# Examples: 7 / 2 -> 7.0 / 2.0 = 3.5 · 6 * 4 -> 6.0 * 4.0 = 24 · 5 // 0 -> Cannot divide by zero

a = float(input("a: "))
op = input("op: ")
b = float(input("b: "))

valid = True
if op == "+":
    result = a + b
elif op == "-":
    result = a - b
elif op == "*":
    result = a * b
elif op == "**":
    result = a ** b
elif (op == "/" or op == "//" or op == "%") and b == 0:   # guard /, // and %
    valid = False
    print("Cannot divide by zero")
elif op == "/":
    result = a / b
elif op == "//":
    result = a // b
elif op == "%":
    result = a % b
else:
    valid = False
    print(f"Unknown operator: {op}")

if valid:
    shown = int(result) if result == int(result) else result
    print(f"{a} {op} {b} = {shown}")
