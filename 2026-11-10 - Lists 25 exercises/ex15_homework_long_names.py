# Lists - Exercise 15 (homework) - Comprehension, filter
# Read n and n one-word names. With a list comprehension keep those with at least
# five characters, keeping the order.
# Input: 5 / Ann Maria Kate Elizabeth Leo  ->  Output: ['Maria', 'Elizabeth']

n = int(input())
names = input().split()
print([name for name in names if len(name) >= 5])
