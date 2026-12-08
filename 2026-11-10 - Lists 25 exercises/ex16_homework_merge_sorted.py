# Lists - Exercise 16 (homework) - Two pointers, append
# Read n and m (both >= 1) and two lists of integers already sorted from smallest to largest. Merge them into one
# sorted list using indexes and loops. sorted() and sort() are forbidden.
# Input: 4 3 / 1 3 7 9 / 2 3 8  ->  Output: [1, 2, 3, 3, 7, 8, 9]

values = [int(v) for v in input().split()]   # (unpacking a, b = ... comes in Lesson 13)
n = values[0]
m = values[1]
a = [int(v) for v in input().split()]
b = [int(v) for v in input().split()]

merged = []
i = 0
j = 0
while i < n and j < m:
    if a[i] <= b[j]:
        merged.append(a[i])
        i += 1
    else:
        merged.append(b[j])
        j += 1
while i < n:
    merged.append(a[i])
    i += 1
while j < m:
    merged.append(b[j])
    j += 1
print(merged)
