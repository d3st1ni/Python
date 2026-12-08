# Strings - Exercise 25 (challenge) - Slicing, find
# Two non-empty strings are given. Find their longest common substring (a continuous fragment that
# appears in both). If there are several, the one that starts earliest in the first string. If they share
# no character, print an empty line.
# Input: banana / ananas  ->  Output: anana

a = input()
b = input()

best = ""
for start in range(len(a)):
    for end in range(start + 1, len(a) + 1):
        piece = a[start:end]
        if len(piece) > len(best) and piece in b:   # only > : the one that starts earliest wins
            best = piece
print(best)
