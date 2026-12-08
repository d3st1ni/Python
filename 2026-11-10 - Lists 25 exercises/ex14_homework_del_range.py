# Lists - Exercise 14 (homework) - del, copy
# Read n, a list of n integers and indexes l, r (0 <= l <= r <= n). Save an independent copy,
# then delete from the original list the elements from index l to r-1 with del. Print the
# changed list and the saved copy.
# Input: 6 / 10 20 30 40 50 60 / 2 5  ->  Output: [10, 20, 60] / [10, 20, 30, 40, 50, 60]

n = int(input())
a = [int(v) for v in input().split()]
values = [int(v) for v in input().split()]   # (unpacking a, b = ... comes in Lesson 13)
l = values[0]
r = values[1]

saved = a.copy()
del a[l:r]            # del also accepts a slice
print(a)
print(saved)
