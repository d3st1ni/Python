# Lists - Exercise 23 (advanced) - pop, loop, modulo
# Read n (n >= 1) and k (k >= 1). The numbers 1 to n stand in a circle. Counting around the circle, remove
# every k-th participant with pop() until one is left. Print their number.
# Input: 7 3  ->  Output: 4

values = [int(v) for v in input().split()]   # (unpacking a, b = ... comes in Lesson 13)
n = values[0]
k = values[1]

circle = list(range(1, n + 1))
pos = 0
while len(circle) > 1:
    pos = (pos + k - 1) % len(circle)     # move forward k-1 positions from where we were
    circle.pop(pos)                       # the next one now takes position pos
print(circle[0])
