# Lesson 9 - Task 9.5 (STRETCH) - Centred pyramid
# Centred pyramid of height N: row k has N - k spaces, then 2k - 1 stars.
# Here you may use ' ' * spaces and '*' * stars.

n = int(input("Height: "))

for row in range(1, n + 1):
    spaces = n - row
    stars = 2 * row - 1
    print(" " * spaces + "*" * stars)
