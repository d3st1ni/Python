# Tuples and Sets - Exercise 17 (homework) - Tuple, duplicates
# Read n connections between places, each as "A B". AB and BA are the same route. Normalise each route to
# a tuple with the alphabetically smaller name first. Print the sorted unique routes and the number
# of duplicate records.
# Input: 5 / A B / B A / A C / C A / C D
# Output: Routes: [('A', 'B'), ('A', 'C'), ('C', 'D')] / Duplicates: 2

n = int(input())
routes = set()
for i in range(n):
    a, b = input().split()
    route = (a, b) if a < b else (b, a)
    routes.add(route)

print("Routes:", sorted(routes))
print("Duplicates:", n - len(routes))
