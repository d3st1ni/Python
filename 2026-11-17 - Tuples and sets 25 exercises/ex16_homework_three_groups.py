# Tuples and Sets - Exercise 16 (homework)
# Read three lines of skills, one group per line. Print the skills common to ALL THREE groups and
# those only in group A (neither in B nor in C). Sort the results.
# Input: python git sql / git sql linux / git web  ->  All three: ['git'] / Only A: ['python']

a = set(input().split())
b = set(input().split())
c = set(input().split())

print("All three:", sorted(a & b & c))
print("Only A:", sorted(a - b - c))
