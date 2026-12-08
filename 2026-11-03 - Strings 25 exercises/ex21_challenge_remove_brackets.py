# Strings - Exercise 21 (challenge) - find, slicing
# A string with several bracketed fragments that do not overlap or nest is given; every [ has
# its ]. Remove all the fragments together with the brackets.
# Input: a[x]b[hide]c  ->  Output: abc

s = input()
start = s.find("[")
while start != -1:
    end = s.find("]", start)
    s = s[:start] + s[end + 1:]      # strings do not change: we build a new one
    start = s.find("[")
print(s)
