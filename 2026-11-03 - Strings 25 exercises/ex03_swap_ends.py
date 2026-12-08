# Strings - Exercise 03 (class) - Indexing, slicing
# A string of at least two characters is given. Swap the first and last character without changing
# the others.
# Input: planet  ->  Output: tlanep

s = input()
print(s[-1] + s[1:-1] + s[0])
