# Lists - Exercise 18 (advanced) - Filter, append
# Read n, n integers and a value x. Build a new list without any occurrence of x, keeping the
# order of the rest. Do not remove elements from the original list while iterating over it.
# Input: 8 / 1 2 1 3 1 4 2 1 / 1  ->  Output: [2, 3, 4, 2]

n = int(input())
a = [int(v) for v in input().split()]
x = int(input())

result = []
for v in a:
    if v != x:
        result.append(v)
print(result)
