# Tuples and Sets - Exercise 02 (class)
# Read x, y, dx and dy on one line. Create the original point (x, y) and a NEW point moved by (dx, dy).
# Print both tuples. The original must not change.
# Input: 3 -2 2 -1  ->  Original: (3, -2) / Moved: (5, -3)

x, y, dx, dy = [int(v) for v in input().split()]
original = (x, y)
moved = (x + dx, y + dy)

print("Original:", original)
print("Moved:", moved)
