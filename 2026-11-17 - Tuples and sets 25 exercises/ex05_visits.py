# Tuples and Sets - Exercise 05 (class)
# Read a line of space-separated names (they may repeat). Print the number of visits, the number
# of distinct people, the extra visits and all unique names in alphabetical order.
# Input: ann bob ann eve bob  ->  Visits: 5 / People: 3 / Extra visits: 2 / Names: ['ann', 'bob', 'eve']

visits = input().split()
people = set(visits)

print("Visits:", len(visits))
print("People:", len(people))
print("Extra visits:", len(visits) - len(people))
print("Names:", sorted(people))
