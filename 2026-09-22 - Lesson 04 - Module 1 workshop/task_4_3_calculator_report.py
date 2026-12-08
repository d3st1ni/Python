# Lesson 4 - Task 4.3 - Calculator report
# Under the results print four booleans: "a > b", "both positive",
# "a divisible by b" and "result of a / b is whole". Then try b = 0 and read the error.

a = float(input("a: "))
b = float(input("b: "))

print(f"Sum:      {a + b:12,.2f}")
print(f"Quotient: {a / b:12,.2f}")
print(f"a > b:            {a > b}")
print(f"Both positive:    {a > 0 and b > 0}")
print(f"a divisible by b: {a % b == 0}")
print(f"a / b is whole:   {a / b == a // b}")

# With b = 0 the program crashes with:
#   ZeroDivisionError: float division by zero
# We cannot avoid it yet: in Lesson 5 (if / else) we fix it.
