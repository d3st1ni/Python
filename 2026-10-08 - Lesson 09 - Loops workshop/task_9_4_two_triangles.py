# Lesson 9 - Task 9.4 (CORE) - Star patterns
# Ask for a height N and print two triangles: first 1, 2, ..., N stars per row; then
# N, N-1, ..., 1. Build each row with an inner loop that prints one * at a time (end=''),
# not with '*' * row.

n = int(input("Height: "))

for row in range(1, n + 1):
    for k in range(row):
        print("*", end="")
    print()

for row in range(n, 0, -1):
    for k in range(row):
        print("*", end="")
    print()
