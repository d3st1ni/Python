# Dictionaries - Exercise 02 (class)
# Read n >= 0 and then n lines "name score". Names are one word and scores are integers. Keep the
# last score of each name. Print the dictionary and the number of distinct names.
# Input: 4 / Ann 7 / Bob 5 / Ann 9 / Cy 5  ->  {'Ann': 9, 'Bob': 5, 'Cy': 5} / 3

n = int(input())
scores = {}
for i in range(n):
    name, score = input().split()
    scores[name] = int(score)      # if it already exists, it is overwritten
print(scores)
print(len(scores))
