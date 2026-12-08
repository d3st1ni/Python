# Lesson 14 - Task 14.5 (STRETCH) - Most frequent word
# Split a lowercase sentence into words. Count the occurrences, then print the most
# frequent word and its count. On a tie, the first one found. If empty, print "No words".
# red blue red blue green -> red 2

words = input('Sentence: ').lower().split()

counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1

if len(counts) == 0:
    print('No words')
else:
    best_word = ''
    best_count = 0
    for w, c in counts.items():
        if c > best_count:            # only > : on a tie the first one stays
            best_word = w
            best_count = c
    print(best_word, best_count)
