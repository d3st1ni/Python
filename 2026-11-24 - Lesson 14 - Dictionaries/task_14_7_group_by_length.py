# Lesson 14 - Task 14.7 (STRETCH) - Group words by length
# Read space-separated words. Build a dictionary whose keys are lengths and whose
# values are lists of words of that length, in the original order.
# cat dog tree a -> {3: ['cat', 'dog'], 4: ['tree'], 1: ['a']}

words = input('Words: ').split()

groups = {}
for w in words:
    length = len(w)
    if length not in groups:
        groups[length] = []         # initialise only if missing
    groups[length].append(w)
print(groups)
