# Dictionaries - Exercise 11 (class) - Dict of dicts
# Read n >= 0 and then n lines "ID name score" (unique IDs). Then read an ID and a new score. Store
# ID -> {name, score}. Update the score if the ID exists; otherwise print "Unknown ID". Then print all
# records "ID name score".
# Input: 3 / s1 Mia 80 / s2 Leo 91 / s3 Mia 70 / s3 95  ->  s1 Mia 80 / s2 Leo 91 / s3 Mia 95

n = int(input())
students = {}
for i in range(n):
    sid, name, score = input().split()
    students[sid] = {'name': name, 'score': int(score)}

sid, new_score = input().split()
if sid in students:
    students[sid]['score'] = int(new_score)
else:
    print("Unknown ID")

for sid, record in students.items():
    print(sid, record['name'], record['score'])
