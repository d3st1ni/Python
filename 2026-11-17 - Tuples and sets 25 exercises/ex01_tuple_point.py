# Tuples and Sets - Exercise 01 (class)
# Read two integers x and y. Store them in a tuple. Print the tuple, its first and last element and a
# new tuple with the coordinates reversed.
# Input: 4 12  ->  Point: (4, 12) / First: 4 / Last: 12 / Reversed: (12, 4)

x, y = [int(v) for v in input().split()]
point = (x, y)

print("Point:", point)
print("First:", point[0])
print("Last:", point[-1])
print("Reversed:", point[::-1])
