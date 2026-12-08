# Lists - Exercise 02 (class) - Slicing
# Read n (n >= 3) and n numbers. Print three lists: the first three; those at indexes 0, 2, 4, ...;
# and all of them in reverse order. Do not modify the original list.
# Input: 6 / 2 4 6 8 10 12  ->  Output: [2, 4, 6] / [2, 6, 10] / [12, 10, 8, 6, 4, 2]

n = int(input())
a = [int(x) for x in input().split()]
print(a[:3])
print(a[::2])
print(a[::-1])
