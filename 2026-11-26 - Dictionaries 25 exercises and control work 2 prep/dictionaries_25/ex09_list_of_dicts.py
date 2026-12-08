# Dictionaries - Exercise 09 (class) - List of dicts
# Read n >= 0 and then n lines "name score" (integer score). Build a list of dictionaries with the
# keys name, score. Print the names with score >= 60 in input order, then how many there are.
# Input: 4 / Mia 90 / Leo 59 / Mia 60 / Zoe 40  ->  Mia / Mia / 2

n = int(input())
records = []
for i in range(n):
    name, score = input().split()
    records.append({'name': name, 'score': int(score)})

count = 0
for record in records:
    if record['score'] >= 60:
        print(record['name'])
        count += 1
print(count)
