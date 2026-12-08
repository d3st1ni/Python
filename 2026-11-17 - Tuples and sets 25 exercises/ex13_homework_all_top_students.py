# Tuples and Sets - Exercise 13 (homework) - Tuple records
# Read n records (name, score), n >= 1. Print the highest score and ALL students with that score,
# in input order. Do not sort the records. Names have no spaces.
# Input: 4 / Amina 80 / Boris 91 / Dina 91 / Eve 75  ->  Top score: 91 / Top students: ['Boris', 'Dina']

n = int(input())
records = []
for i in range(n):
    name, score = input().split()
    records.append((name, int(score)))

top = records[0][1]
for name, score in records:
    if score > top:
        top = score

top_students = []
for name, score in records:
    if score == top:
        top_students.append(name)

print("Top score:", top)
print("Top students:", top_students)
