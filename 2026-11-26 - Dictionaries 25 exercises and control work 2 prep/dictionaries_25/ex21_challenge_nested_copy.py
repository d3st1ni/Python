# Dictionaries - Exercise 21 (advanced) - Nested copy
# With a = {"Mon": ["Math"], "Tue": ["Python"]}, make an independent copy b, including its lists.
# Read a day (Mon or Tue) and a subject. Add the subject only to b. Print a and b.
# Input: Mon Java  ->  {'Mon': ['Math'], 'Tue': ['Python']} / {'Mon': ['Math', 'Java'], 'Tue': ['Python']}

a = {"Mon": ["Math"], "Tue": ["Python"]}

b = {}
for day, subjects in a.items():
    b[day] = subjects.copy()     # copy every list too (a.copy() would share them)

day, subject = input().split()
b[day].append(subject)

print(a)
print(b)
