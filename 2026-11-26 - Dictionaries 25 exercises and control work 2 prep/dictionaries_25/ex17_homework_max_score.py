# Dictionaries - Exercise 17 (homework) - Dict of lists
# Read n >= 0 and then n lines "name scores..." (unique names; zero or more integer scores). Build a
# dictionary name -> list of scores. Print each name and its maximum, or "No grades".
# Input: 3 / Mia 80 90 / Leo / Zoe 70 60  ->  Mia 90 / Leo No grades / Zoe 70

n = int(input())
grades = {}
for i in range(n):
    parts = input().split()
    grades[parts[0]] = [int(g) for g in parts[1:]]

for name, scores in grades.items():
    if len(scores) == 0:
        print(name, "No grades")
    else:
        print(name, max(scores))
