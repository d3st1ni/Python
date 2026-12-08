# Lists - Exercise 12 (homework) - Built-in functions
# Read n (n >= 1) and n integers. Print the minimum, the maximum and the sum separated by spaces.
# Input: 5 / 3 8 -2 5 1  ->  Output: -2 8 15

n = int(input())
a = [int(v) for v in input().split()]
print(min(a), max(a), sum(a))
