# Control Work 2 Prep - Part B - Task 2: collections -> compare -> filter -> sort
# Similar example: read two lists of integers. Keep the common numbers greater than 5, sorted;
# also print every distinct value from either list.
# Input: 7 1 7 6 / 2 6 7  ->  [6, 7] / [1, 2, 6, 7]

a = [int(x) for x in input().split()]
b = [int(x) for x in input().split()]

common = set(a) & set(b)
large = [x for x in common if x > 5]
large.sort()
print(large)
print(sorted(set(a) | set(b)))
