# Tuples and Sets - Exercise 04 (class) - Tuples, maximum
# Read n records (name and integer score). Find the highest score without sorting. If several share the
# maximum, keep the FIRST in input order. If n = 0, print "No records".
# Input: 4 / Amina 82 / Dina 91 / Boris 57 / Eve 91  ->  Best: Dina 91

n = int(input())
records = []
for i in range(n):
    name, score = input().split()
    records.append((name, int(score)))

if n == 0:
    print("No records")
else:
    best_name, best_score = records[0]
    for name, score in records:
        if score > best_score:
            best_name, best_score = name, score
    print("Best:", best_name, best_score)
