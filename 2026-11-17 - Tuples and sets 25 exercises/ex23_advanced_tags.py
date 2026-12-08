# Tuples and Sets - Exercise 23 (advanced)
# Read a line of comma-separated tags. Ignore empty ones, outer spaces and
# case. Use a SET COMPREHENSION to build the unique normalised tags. Print them in
# alphabetical order and how many there are.
# Input: " Python , SQL, python , , Git, SQL"  ->  Tags: ['git', 'python', 'sql'] / Count: 3

raw = input().split(",")
tags = {t.strip().lower() for t in raw if t.strip() != ""}

print("Tags:", sorted(tags))
print("Count:", len(tags))
