# Lesson 8 - Task 8.3 - Star patterns
# Print a right triangle of 5 rows of *, then an upside-down one. Each row is built
# with an inner loop that prints one * at a time with end=''.

for row in range(1, 6):
    for k in range(row):
        print("*", end="")
    print()

print()

for row in range(5, 0, -1):
    for k in range(row):
        print("*", end="")
    print()
