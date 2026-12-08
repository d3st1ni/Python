# Lists - Exercise 19 (advanced) - Indexing, slicing
# Read n (n >= 1) and n integers. Find the longest continuous run in which each value is
# strictly greater than the previous one. On a tie, the first one. Print it as a list.
# Input: 9 / 5 2 3 4 8 1 2 3 0  ->  Output: [2, 3, 4, 8]

n = int(input())
a = [int(v) for v in input().split()]

best_start = 0
best_len = 1
start = 0
for i in range(1, n):
    if a[i] <= a[i - 1]:          # the run breaks: a new one starts at i
        start = i
    if i - start + 1 > best_len:
        best_len = i - start + 1
        best_start = start
print(a[best_start:best_start + best_len])
