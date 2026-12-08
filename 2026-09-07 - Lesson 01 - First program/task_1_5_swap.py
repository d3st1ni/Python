# Lesson 1 - Task 1.5
# Swap the values of a = 5 and b = 10. Print the values before and after the swap.
# Careful: a = b and then b = a does NOT work, the value of a is lost. You need a temporary variable.

a = 5
b = 10
print("Before: a =", a, "b =", b)

temp = a     # keep a in a temporary "box"
a = b
b = temp

print("After:  a =", a, "b =", b)
