# Tuples and Sets - Exercise 20 (advanced) - Groups, overlap
# Read integers a and b (a <= b) and then a line of observed integers from [a, b] (there may be repeats).
# Print in ascending order the numbers of [a, b] that are missing, and how many.
# Input: 1 10 / 1 3 3 7 10  ->  Missing: [2, 4, 5, 6, 8, 9] / Count: 6

a, b = [int(v) for v in input().split()]
observed = {int(v) for v in input().split()}

missing = sorted(set(range(a, b + 1)) - observed)
print("Missing:", missing)
print("Count:", len(missing))
