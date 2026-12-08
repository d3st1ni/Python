# Dictionaries - Exercise 10 (class) - Nested records
# Read n >= 0 and then n lines "course student score". Build a dictionary course -> list of scores.
# For each course print its name, how many scores it has and the average (1 decimal), in order of appearance.
# Input: 4 / Python Mia 80 / Java Leo 70 / Python Zoe 100 / Java Mia 90  ->  Python 2 90.0 / Java 2 80.0

n = int(input())
courses = {}
for i in range(n):
    course, student, score = input().split()
    if course not in courses:
        courses[course] = []
    courses[course].append(int(score))

for course, scores in courses.items():
    print(course, len(scores), f"{sum(scores) / len(scores):.1f}")
