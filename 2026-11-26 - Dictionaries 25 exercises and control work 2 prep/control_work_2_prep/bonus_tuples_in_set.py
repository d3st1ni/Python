# Control Work 2 Prep - Bonus: tuple records
# A tuple of integers can be a member of a set. Repeated pairs count once.
# Output: [(1, 4), (2, 3)] / 2

points = [(1, 4), (2, 3), (1, 4)]
unique = set(points)
print(sorted(unique))
print(len(unique))
