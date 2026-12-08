# Dictionaries - Exercise 05 (class)
# With points = {"Ann": 12, "Bob": 8, "Cy": 12}, print the list of names with keys(), the total points
# with values() and then the name and score of those with 12, in insertion order (items()).
# No input  ->  ['Ann', 'Bob', 'Cy'] / 32 / Ann 12 / Cy 12

points = {"Ann": 12, "Bob": 8, "Cy": 12}

print(list(points.keys()))

total = 0
for p in points.values():
    total += p
print(total)

for name, score in points.items():
    if score == 12:
        print(name, score)
