# Lists - Exercise 05 (class) - remove, pop
# Read n (n >= 2), a list, a value x and an index i. First remove the first occurrence of x with
# remove() (x surely exists). Then remove the element at index i with pop() (valid index).
# Print the element removed with pop() and the final list.
# Input: 5 / 7 3 7 9 1 / 7 / 2  ->  Output: 9 / [3, 7, 1]

n = int(input())
a = [int(v) for v in input().split()]
x = int(input())
i = int(input())

a.remove(x)
popped = a.pop(i)
print(popped)
print(a)
