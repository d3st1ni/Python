# Lesson 12 - Task 12.L1 (CORE) - Numbers three ways
# nums = [-3, 0, 2, 5]. Build three lists with comprehensions: all squares; only the
# positives; squares of only the positives. Then expand one of them as a for loop.
# Expected: [9, 0, 4, 25] · [2, 5] · [4, 25]

nums = [-3, 0, 2, 5]

squares = [n * n for n in nums]
positive = [n for n in nums if n > 0]
positive_squares = [n * n for n in nums if n > 0]

print(squares)
print(positive)
print(positive_squares)

# The same positive_squares written as a for loop
expanded = []
for n in nums:
    if n > 0:
        expanded.append(n * n)
print(expanded)
print(nums)          # the original does not change
