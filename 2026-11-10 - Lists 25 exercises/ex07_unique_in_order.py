# Lists - Exercise 07 (class) - Loop, append, in
# Read n and n integers. Build a new list with only the first occurrence of each value,
# keeping the order. set() and dict are not allowed.
# Input: 8 / 4 2 4 7 2 9 7 5  ->  Output: [4, 2, 7, 9, 5]

n = int(input())
a = [int(v) for v in input().split()]

unique = []
for v in a:
    if v not in unique:
        unique.append(v)
print(unique)
