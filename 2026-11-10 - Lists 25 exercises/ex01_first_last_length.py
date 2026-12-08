# Lists - Exercise 01 (class) - Indexing
# Read n (n >= 1) and n integers. Print the first and last element on one line and the length
# of the list on the next.
# Input: 5 / 12 18 15 20 9  ->  Output: 12 9 / 5

n = int(input())
a = [int(x) for x in input().split()]
print(a[0], a[-1])
print(len(a))
