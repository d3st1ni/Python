# Lesson 12 - Task 12.6 (STRETCH) - Unique in order
# From ["a","b","a","c","b","d"] build ["a","b","c","d"]. Keep the first occurrences,
# no set() or dict.

letters = ['a', 'b', 'a', 'c', 'b', 'd']

unique = []
for letter in letters:
    if letter not in unique:
        unique.append(letter)

print(unique)   # ['a', 'b', 'c', 'd']
print(letters)  # unchanged
