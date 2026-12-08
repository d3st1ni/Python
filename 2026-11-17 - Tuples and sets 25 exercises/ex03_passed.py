# Tuples and Sets - Exercise 03 (class) - Tuple records
# Read n and then n lines with a name (one word) and an integer score. Store the data as a list of
# tuples (name, score). Using unpacking, print the names with a score of at least 60, in input order.
# Input: 3 / Amina 82 / Boris 57 / Dina 91  ->  Passed: ['Amina', 'Dina']

n = int(input())
records = []
for i in range(n):
    name, score = input().split()
    records.append((name, int(score)))

passed = []
for name, score in records:
    if score >= 60:
        passed.append(name)
print("Passed:", passed)
