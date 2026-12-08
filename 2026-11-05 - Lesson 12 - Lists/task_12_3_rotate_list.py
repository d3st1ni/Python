# Lesson 12 - Task 12.3 (STRETCH) - Rotate the list
# Rotate [1, 2, 3, 4, 5] left by k positions. For k = 2: [3, 4, 5, 1, 2].
# Use slices; handle k larger than the length.

data = [1, 2, 3, 4, 5]
k = int(input('Rotate by: '))

if len(data) > 0:
    k = k % len(data)              # k = 7 is the same as k = 2
    rotated = data[k:] + data[:k]
else:
    rotated = []

print(rotated)
print('Original:', data)
