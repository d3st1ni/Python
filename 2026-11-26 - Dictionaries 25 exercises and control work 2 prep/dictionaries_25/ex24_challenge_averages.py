# Dictionaries - Exercise 24 (advanced)
# Read n >= 0 and then n lines "name scores..." (unique names, integer scores). Store name -> list of
# scores. Print each one's average (1 decimal) or "No grades", then the average of all scores or
# "No grades".
# Input: 3 / Mia 80 100 / Leo / Zoe 70  ->  Mia 90.0 / Leo No grades / Zoe 70.0 / Overall: 83.3

n = int(input())
grades = {}
for i in range(n):
    parts = input().split()
    grades[parts[0]] = [int(g) for g in parts[1:]]

all_total = 0
all_count = 0
for name, scores in grades.items():
    if len(scores) == 0:
        print(name, "No grades")
    else:
        print(name, f"{sum(scores) / len(scores):.1f}")
        all_total += sum(scores)
        all_count += len(scores)

if all_count == 0:
    print("Overall: No grades")
else:
    print(f"Overall: {all_total / all_count:.1f}")
