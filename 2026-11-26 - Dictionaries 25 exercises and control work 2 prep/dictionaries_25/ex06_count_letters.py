# Dictionaries - Exercise 06 (class)
# Read a string of lowercase letters and spaces. Count each letter, ignoring spaces. Print the
# dictionary in order of first appearance.
# Input: a b a c a  ->  {'a': 3, 'b': 1, 'c': 1}

text = input()
counts = {}
for ch in text:
    if ch != " ":
        counts[ch] = counts.get(ch, 0) + 1
print(counts)
