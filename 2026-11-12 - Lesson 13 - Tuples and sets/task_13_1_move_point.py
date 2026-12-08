# Lesson 13 - Task 13.1 (CORE) - Move a point
# Start with point = (3, -2). Unpack x and y. Build a NEW tuple moved by 2 in x and -1 in y.
# Print x, y, the moved one and the original.  Moved: (5, -3). Original: (3, -2).

point = (3, -2)
x, y = point                   # unpacking by position
moved = (x + 2, y - 1)         # new tuple; point does not change

print('x:', x, 'y:', y)
print('Moved:', moved)
print('Original:', point)
