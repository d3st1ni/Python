# Lesson 13 - Task 13.2 (STRETCH) - Who passed?
# With [("Amina", 82), ("Boris", 57), ("Dina", 91)], unpack each record in a loop.
# Build a list with the names whose score is at least 60. Expected: ["Amina", "Dina"], in order.

records = [("Amina", 82), ("Boris", 57), ("Dina", 91)]

passed = []
for name, score in records:
    if score >= 60:
        passed.append(name)
print(passed)
