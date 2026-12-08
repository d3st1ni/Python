# Lesson 13 - Task 13.4 (CORE) - Count people, not visits
# visits = ["ann", "bob", "ann", "eve", "bob"]. Print the visits, the distinct people, the extra
# repeat visits and the sorted names.  Counts: 5, 3, 2. Use set() and len().

visits = ["ann", "bob", "ann", "eve", "bob"]
people = set(visits)

print("Visits:", len(visits))
print("People:", len(people))
print("Extra visits:", len(visits) - len(people))
print("Names:", sorted(people))
