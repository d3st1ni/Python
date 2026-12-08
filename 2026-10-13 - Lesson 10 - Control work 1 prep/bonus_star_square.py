# Lesson 10 - Control Work 1 Prep - Bonus (+0.5): a pattern with nested loops
# Example (not the real one): an N × N square of stars.

n = int(input('Size: '))
for r in range(n):
    for c in range(n):
        print('*', end='')
    print()
