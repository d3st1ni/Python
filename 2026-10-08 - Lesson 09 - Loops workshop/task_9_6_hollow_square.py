# Lesson 9 - Task 9.6 (STRETCH+) - Hollow square
# Hollow N × N square: stars on the border and spaces inside. Then (if there is time) a hollow diamond.

n = int(input("Size: "))

for r in range(n):
    for c in range(n):
        if r == 0 or r == n - 1 or c == 0 or c == n - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()

# Hollow diamond of "radius" n: top half (including the middle row) and bottom half
for row in range(1, n + 1):
    line = " " * (n - row) + "*"
    if row > 1:
        line += " " * (2 * row - 3) + "*"
    print(line)
for row in range(n - 1, 0, -1):
    line = " " * (n - row) + "*"
    if row > 1:
        line += " " * (2 * row - 3) + "*"
    print(line)
