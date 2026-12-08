# Dictionaries - Exercise 23 (advanced)
# Read lowercase words on one line. Group anagrams using as key a tuple of the sorted
# letters. Print only the groups of at least two words, keeping the order of groups and words
# (with repeats).
# Input: eat tea cat ate dog tac  ->  ['eat', 'tea', 'ate'] / ['cat', 'tac']

groups = {}
for word in input().split():
    key = tuple(sorted(word))       # 'eat' -> ('a', 'e', 't')
    if key not in groups:
        groups[key] = []
    groups[key].append(word)

for words in groups.values():
    if len(words) >= 2:
        print(words)
