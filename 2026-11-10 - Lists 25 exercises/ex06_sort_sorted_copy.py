# Lists - Exercise 06 (class) - sort, sorted, copy
# Read n and n integers. Print the original list, a new ascending list and a separate copy
# sorted descending. Use sorted() and copy() + sort(); the original data does not change.
# Input: 5 / 12 20 12 9 15
# Output: [12, 20, 12, 9, 15] / [9, 12, 12, 15, 20] / [20, 15, 12, 12, 9]

n = int(input())
a = [int(v) for v in input().split()]

ascending = sorted(a)
descending = a.copy()
descending.sort(reverse=True)

print(a)
print(ascending)
print(descending)
