# Lists - Exercise 21 (advanced) - Comprehension, order
# Read n and n integers. Build a new list: first the negatives, then the zeros, then the
# positives. Keep the relative order within each group; do not sort.
# Input: 6 / 3 -1 0 -4 2 0  ->  Output: [-1, -4, 0, 0, 3, 2]

n = int(input())
a = [int(v) for v in input().split()]

result = [v for v in a if v < 0] + [v for v in a if v == 0] + [v for v in a if v > 0]
print(result)
