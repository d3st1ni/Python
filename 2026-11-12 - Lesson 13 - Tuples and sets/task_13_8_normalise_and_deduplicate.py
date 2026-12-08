# Lesson 13 - Task 13.8 (STRETCH) - Normalise then deduplicate
# raw = [" Python ","SQL","python",""," "," Git"]. Use a set comprehension: strip, lowercase,
# drop empty ones. Print the sorted values and how many there are.
# Expected: ["git", "python", "sql"]. Count: 3.

raw = [" Python ", "SQL", "python", "", "  ", " Git"]

skills = {s.strip().lower() for s in raw if s.strip() != ""}
print(sorted(skills))
print("Count:", len(skills))
