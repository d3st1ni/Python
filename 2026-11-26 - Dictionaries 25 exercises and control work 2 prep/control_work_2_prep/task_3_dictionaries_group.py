# Control Work 2 Prep - Part B - Task 3: dictionaries -> group -> accumulate -> report
# Similar example: read city/name pairs. Group the names by city and print each city with
# its number of entries.
# Input: 3 / Kazan Mia / Ufa Leo / Kazan Zoe  ->  Kazan 2 / Ufa 1

n = int(input())
data = {}
for i in range(n):
    city, name = input().split()
    if city not in data:
        data[city] = []          # initialise each group only once
    data[city].append(name)

for city, names in data.items():
    print(city, len(names))
