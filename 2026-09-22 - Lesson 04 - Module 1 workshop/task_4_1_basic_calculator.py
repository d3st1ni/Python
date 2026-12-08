# Lesson 4 - Task 4.1 - Basic calculator
# Ask for two numbers and print the sum, difference, product and quotient, each on its own line,
# with 2 decimals and the numbers aligned in one column.
# Example: Sum: 15.50  Difference: 5.50  Product: 52.50  Quotient: 2.10

a = float(input("a: "))
b = float(input("b: "))

total = a + b
difference = a - b
product = a * b
quotient = a / b

print("=== Calculator ===")
print(f"Sum:        {total:12,.2f}")
print(f"Difference: {difference:12,.2f}")
print(f"Product:    {product:12,.2f}")
print(f"Quotient:   {quotient:12,.2f}")
print("==================")
