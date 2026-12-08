# Lesson 3 - Homework - Block A (basic, 5 tasks)

# ---------------------------------------------------------------
# Question 1: For x = 12, y = 20 print all six comparisons with labels.
x = 12
y = 20
print(f"{x} == {y}: {x == y}")
print(f"{x} != {y}: {x != y}")
print(f"{x} < {y}: {x < y}")
print(f"{x} > {y}: {x > y}")
print(f"{x} <= {y}: {x <= y}")
print(f"{x} >= {y}: {x >= y}")

# ---------------------------------------------------------------
# Question 2: Ask for a number and print whether it is between 1 and 100 inclusive (chained).
n = int(input("Number: "))
print(f"Between 1 and 100: {1 <= n <= 100}")

# ---------------------------------------------------------------
# Question 3: Ask for a word and print whether it has more than 5 letters and comes before "m" alphabetically.
word = input("Word: ")
print(f"Long and before 'm': {len(word) > 5 and word < 'm'}")

# ---------------------------------------------------------------
# Question 4: Print a truth table for A and B using two bool variables and four print() calls.
A = True
B = True
print(f"{A} and {B} = {A and B}")
B = False
print(f"{A} and {B} = {A and B}")
A = False
B = True
print(f"{A} and {B} = {A and B}")
B = False
print(f"{A} and {B} = {A and B}")

# ---------------------------------------------------------------
# Question 5: Cast "7", "7.0", 7.9 and True to int, float and str; print the results and types.
print(int("7"), type(int("7")), float("7"), type(float("7")), str("7"), type(str("7")))
# print(int("7.0"))   # ValueError: int() does not accept "7.0" as text
print(int(float("7.0")), float("7.0"), type(float("7.0")), str("7.0"), type(str("7.0")))
print(int(7.9), type(int(7.9)), float(7.9), str(7.9), type(str(7.9)))    # int cuts: 7
print(int(True), type(int(True)), float(True), str(True), type(str(True)))  # 1 1.0 'True'
