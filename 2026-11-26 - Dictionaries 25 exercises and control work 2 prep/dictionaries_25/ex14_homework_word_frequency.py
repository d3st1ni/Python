# Dictionaries - Exercise 14 (homework)
# Read a line of words without punctuation. Count the frequencies case-insensitively. Print the
# dictionary in order of first appearance of the normalised words.
# Input: Hi hi BYE hi  ->  {'hi': 3, 'bye': 1}

counts = {}
for word in input().lower().split():
    counts[word] = counts.get(word, 0) + 1
print(counts)
