# Tuples and Sets - Exercise 12 (homework) - Tuple, count, index
# Read n (n >= 3), then n integers on one line and then a target number. Build a tuple and
# print the ends, the middle slice without the first and last, how many times the
# target appears, the index of its first occurrence (or -1 if absent) and the original tuple unchanged.
# Input: 5 / 8 3 8 1 5 / 8
# Output: Ends: 8 5 / Middle: (3, 8, 1) / Count: 2 / First index: 0 / Original: (8, 3, 8, 1, 5)

n = int(input())
values = tuple([int(v) for v in input().split()])
target = int(input())

print("Ends:", values[0], values[-1])
print("Middle:", values[1:-1])
print("Count:", values.count(target))
print("First index:", values.index(target) if target in values else -1)
print("Original:", values)
