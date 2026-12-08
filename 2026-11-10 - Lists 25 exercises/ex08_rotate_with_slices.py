# Lists - Exercise 08 (class) - Slicing, copy
# Read n (n >= 1), a non-negative k and n numbers. Use slices to rotate the list k positions to the
# left. k may be larger than n. Print the rotated list and the original.
# Input: 5 7 / 1 2 3 4 5  ->  Output: [3, 4, 5, 1, 2] / [1, 2, 3, 4, 5]

values = [int(v) for v in input().split()]   # (unpacking a, b = ... comes in Lesson 13)
n = values[0]
k = values[1]
a = [int(v) for v in input().split()]

k = k % n
rotated = a[k:] + a[:k]
print(rotated)
print(a)
