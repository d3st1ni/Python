# Lesson 12 - Homework - Block A (CORE, 3 tasks)

# ---------------------------------------------------------------
# Question A1: Ask for five numbers and print the smallest, the largest and the sum.
numbers = []
for i in range(5):
    numbers.append(float(input(f"Number {i + 1}: ")))
print("Smallest:", min(numbers))
print("Largest:", max(numbers))
print("Sum:", sum(numbers))

# ---------------------------------------------------------------
# Question A2: Replace every negative value with 0 in an existing list.
values = [3, -1, 7, 0, -4, 9]
for i in range(len(values)):
    if values[i] < 0:
        values[i] = 0
print(values)        # [3, 0, 7, 0, 0, 9]

# ---------------------------------------------------------------
# Question A3: Reverse the ORDER of a list using a slice; do not change the original.
source = [1, 2, 3, 4, 5]
reversed_list = source[::-1]
print(reversed_list)  # [5, 4, 3, 2, 1]
print(source)         # [1, 2, 3, 4, 5]
