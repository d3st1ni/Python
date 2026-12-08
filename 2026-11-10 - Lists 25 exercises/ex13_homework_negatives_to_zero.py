# Lists - Exercise 13 (homework) - Indexing, mutation
# Read n and n integers. Modify the existing list so every negative becomes zero.
# Use a loop over indexes, not a new list.
# Input: 6 / 3 -1 7 0 -4 9  ->  Output: [3, 0, 7, 0, 0, 9]

n = int(input())
a = [int(v) for v in input().split()]
for i in range(len(a)):
    if a[i] < 0:
        a[i] = 0
print(a)
