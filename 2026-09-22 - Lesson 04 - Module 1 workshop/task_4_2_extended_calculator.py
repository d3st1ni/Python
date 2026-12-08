# Lesson 4 - Task 4.2 - Extended calculator
# Add floor division, remainder, a ** b, the average of the two numbers and
# "a is X% of b" as a percentage with 1 decimal.

a = float(input("a: "))
b = float(input("b: "))

print(f"Sum:            {a + b:14,.2f}")
print(f"Difference:     {a - b:14,.2f}")
print(f"Product:        {a * b:14,.2f}")
print(f"Quotient:       {a / b:14,.2f}")
print(f"Floor division: {a // b:14,.2f}")
print(f"Remainder:      {a % b:14,.2f}")
print(f"Power a ** b:   {a ** b:14.3e}")     # can be huge -> scientific notation
print(f"Average:        {(a + b) / 2:14,.2f}")
print(f"a is {a / b:.1%} of b")
