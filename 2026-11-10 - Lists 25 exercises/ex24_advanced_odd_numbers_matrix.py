# Lists - Exercise 24 (advanced) - Nested comprehension
# Read r and c (both >= 1) and then r lines of c integers. Store them as a list of lists. With a nested list
# comprehension build a flat list with all the odd numbers, going row by row.
# Input: 2 3 / 1 2 3 / 4 5 6  ->  Output: [1, 3, 5]

values = [int(v) for v in input().split()]   # (unpacking a, b = ... comes in Lesson 13)
r = values[0]
c = values[1]
matrix = [[int(v) for v in input().split()] for row in range(r)]

odds = [v for row in matrix for v in row if v % 2 != 0]
print(odds)
