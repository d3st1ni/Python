# Dictionaries - Exercise 18 (advanced)
# Read a line of words without punctuation. Case-insensitively, find the most frequent word
# and its count. On a tie, the first one found. For empty input print "No words".
# Input: Red blue blue red green  ->  red 2

counts = {}
for word in input().lower().split():
    counts[word] = counts.get(word, 0) + 1

if len(counts) == 0:
    print("No words")
else:
    best_word = ""
    best_count = 0
    for word, count in counts.items():
        if count > best_count:
            best_word = word
            best_count = count
    print(best_word, best_count)
