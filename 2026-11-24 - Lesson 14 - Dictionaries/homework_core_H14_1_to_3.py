# Lesson 14 - Homework - Core (H14.1-H14.3)

# ---------------------------------------------------------------
# Question H14.1: Update a record. Start with {name: Mia, year: 1}. Change year to 2 and add city Kazan.
# Print the result.  Example: year 2; city Kazan
record = {'name': 'Mia', 'year': 1}
record['year'] = 2
record['city'] = 'Kazan'
print(record)

# ---------------------------------------------------------------
# Question H14.2: Total points. With the points of three players, print the total and the players with
# more than 10 points.  Example: Ann 12, Bob 8, Cy 15 -> 35; Ann, Cy
points = {'Ann': 12, 'Bob': 8, 'Cy': 15}
total = 0
for p in points.values():
    total += p
above = [name for name, p in points.items() if p > 10]
print(total)
print(', '.join(above))

# ---------------------------------------------------------------
# Question H14.3: Word counter. Count words case-insensitively using split(). Print the
# counts.  Example: Hi hi bye -> hi: 2, bye: 1
text = 'Hi hi bye'
counts = {}
for w in text.lower().split():
    counts[w] = counts.get(w, 0) + 1
for w, c in counts.items():
    print(f'{w}: {c}')
