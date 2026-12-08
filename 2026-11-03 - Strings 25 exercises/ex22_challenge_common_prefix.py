# Strings - Exercise 22 (challenge) - Indexing, loop
# Two non-empty strings are given. Find their longest common prefix. If there is none, print an empty line.
# Input: program / progress  ->  Output: progr

a = input()
b = input()

prefix = ""
shortest = len(a) if len(a) < len(b) else len(b)
for i in range(shortest):
    if a[i] != b[i]:
        break
    prefix += a[i]
print(prefix)
