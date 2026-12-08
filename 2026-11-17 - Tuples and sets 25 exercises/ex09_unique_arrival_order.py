# Tuples and Sets - Exercise 09 (class)
# Read space-separated names. Build a NEW list with only the first occurrence of each
# name, in arrival order. Use a set for checking and a list for the answer. No
# list(set(...)). Also print the original list.
# Input: ann bob ann cy bob  ->  Unique: ['ann', 'bob', 'cy'] / Original: [...]

names = input().split()

seen = set()
unique = []
for name in names:
    if name not in seen:
        seen.add(name)
        unique.append(name)

print("Unique:", unique)
print("Original:", names)
