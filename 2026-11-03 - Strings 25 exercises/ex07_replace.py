# Strings - Exercise 07 (class) - replace
# Three lines are given: a text, a non-empty substring old and a string new. Replace all
# (non-overlapping) occurrences of old with new and print the resulting text. new may be empty.
# Input: a--b--c / -- / /  ->  Output: a/b/c

text = input()
old = input()
new = input()
print(text.replace(old, new))
