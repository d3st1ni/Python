# Lists - Exercise 20 (advanced) - append, mutation
# Read n (n >= 1) and n integers. Compress equal consecutive values. Print two lists: the
# value of each group and the length of each group. Repeats separated by other numbers are different
# groups.
# Input: 8 / 1 1 3 3 3 2 1 1  ->  Output: [1, 3, 2, 1] / [2, 3, 1, 2]

n = int(input())
a = [int(v) for v in input().split()]

values = [a[0]]
lengths = [1]
for i in range(1, n):
    if a[i] == values[-1]:
        lengths[-1] += 1          # same group: add 1 to the last length
    else:
        values.append(a[i])
        lengths.append(1)
print(values)
print(lengths)
