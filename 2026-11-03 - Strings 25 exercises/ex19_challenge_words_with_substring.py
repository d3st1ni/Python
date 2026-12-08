# Strings - Exercise 19 (challenge) - split, find
# A non-empty substring and a line of words are given. Count how many words contain the
# substring. Case-sensitive.
# Input: dat / data database metadata physics  ->  Output: 3

sub = input()
words = input().split()

count = 0
for w in words:
    if w.find(sub) != -1:
        count += 1
print(count)
