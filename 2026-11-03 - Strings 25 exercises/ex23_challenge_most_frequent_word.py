# Strings - Exercise 23 (challenge) - split, loop
# A non-empty line of words is given. Find the most frequent word and how many times it appears.
# On a tie, the one that appeared first. Case-sensitive.
# Input: red blue red green blue red  ->  Output: red / 3

words = input().split()

best_word = ""
best_count = 0
for w in words:
    count = 0
    for other in words:           # count by hand how many times w appears
        if other == w:
            count += 1
    if count > best_count:        # only > : so the first one wins on a tie
        best_word = w
        best_count = count
print(best_word)
print(best_count)
