# Lesson 13 - Task 13.7 (STRETCH) - Unique, in arrival order
# names = ["ann","bob","ann","cy","bob"]. Build a NEW list with the first occurrences.
# Use a set seen for membership checks and a list for the output order.
# Expected: ["ann", "bob", "cy"].

names = ["ann", "bob", "ann", "cy", "bob"]

seen = set()
unique = []
for name in names:
    if name not in seen:
        seen.add(name)
        unique.append(name)
print(unique)
