# Lists - Exercise 09 (class) - Mutation, alias, copy
# Read n, a list of n integers and three integers i, x, y. Create b = a and an independent copy
# c = a.copy(). Through b, change the element at index i to x and append y. Print a, c and a is b.
# Input: 4 / 3 1 2 8 / 1 7 9  ->  Output: [3, 7, 2, 8, 9] / [3, 1, 2, 8] / True

n = int(input())
a = [int(v) for v in input().split()]
values = [int(v) for v in input().split()]   # (unpacking a, b = ... comes in Lesson 13)
i = values[0]
x = values[1]
y = values[2]

b = a            # alias: the SAME object
c = a.copy()     # new object
b[i] = x
b.append(y)

print(a)
print(c)
print(a is b)
