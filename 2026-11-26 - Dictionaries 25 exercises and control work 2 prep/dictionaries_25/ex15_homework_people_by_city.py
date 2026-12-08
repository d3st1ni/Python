# Dictionaries - Exercise 15 (homework) - Grouping
# Read n >= 0 and then n lines "person city" (unique names, one-word cities). Build a
# dictionary city -> list of people in input order. Print it.
# Input: 4 / Ann Kazan / Bob Ufa / Cy Kazan / Dan Ufa  ->  {'Kazan': ['Ann', 'Cy'], 'Ufa': ['Bob', 'Dan']}

n = int(input())
by_city = {}
for i in range(n):
    person, city = input().split()
    if city not in by_city:
        by_city[city] = []
    by_city[city].append(person)
print(by_city)
