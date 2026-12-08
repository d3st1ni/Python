# Lists - Exercise 10 (class) - List comprehension
# Read n and n integers. With a single list comprehension build the list of squares of the
# numbers that are both positive and even. Do not modify the original list.
# Input: 8 / 12 -3 0 7 4 -8 5 2  ->  Output: [144, 16, 4]

n = int(input())
a = [int(v) for v in input().split()]
print([v * v for v in a if v > 0 and v % 2 == 0])
