# Lists - Exercise 04 (class) - append, extend, insert
# Read n and a list of n integers. The next line has two integers to add with extend().
# Then an index i and a value x for insert(i, x); the last line has y for append(y).
# Print the final list.
# Input: 3 / 10 20 30 / 40 50 / 1 15 / 99  ->  Output: [10, 15, 20, 30, 40, 50, 99]

n = int(input())
a = [int(x) for x in input().split()]
a.extend([int(x) for x in input().split()])
values = [int(v) for v in input().split()]   # (unpacking a, b = ... comes in Lesson 13)
i = values[0]
x = values[1]
a.insert(i, x)
a.append(int(input()))
print(a)
