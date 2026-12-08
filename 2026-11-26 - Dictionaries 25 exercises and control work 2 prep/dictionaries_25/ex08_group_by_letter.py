# Dictionaries - Exercise 08 (class) - Dict of lists
# Read a line of lowercase words. Group them by their first letter: key = letter, value = list
# of words. Keep repeats and order. Print the dictionary.
# Input: cat dog car cat ant  ->  {'c': ['cat', 'car', 'cat'], 'd': ['dog'], 'a': ['ant']}

groups = {}
for word in input().split():
    first = word[0]
    if first not in groups:
        groups[first] = []
    groups[first].append(word)
print(groups)
