# Lesson 14 - Homework - Extensions (H14.4-H14.6)

# ---------------------------------------------------------------
# Question H14.4: Reverse a directory. Given each person's city, build the people of each city,
# keeping the order.  Example: Ann: A, Bob: B, Cy: A -> A: [Ann, Cy], B: [Bob]
city_by_person = {'Ann': 'A', 'Bob': 'B', 'Cy': 'A'}
people_by_city = {}
for person, city in city_by_person.items():
    if city not in people_by_city:
        people_by_city[city] = []
    people_by_city[city].append(person)
print(people_by_city)

# ---------------------------------------------------------------
# Question H14.5: Merge stock. Merge two stock dictionaries adding the quantities of the shared
# keys. The inputs must not change.  Example: a:2,b:1 + b:3,c:5 -> a:2,b:4,c:5
a = {'a': 2, 'b': 1}
b = {'b': 3, 'c': 5}
merged = a.copy()                 # copy: a does not change
for key, qty in b.items():
    merged[key] = merged.get(key, 0) + qty
print(merged)
print(a, b)

# ---------------------------------------------------------------
# Question H14.6: Highest grade. Extend the gradebook: show each student's highest grade or
# "No grades".  Example: Mia [80,90] -> 90; Leo [] -> No grades
students = {
    's01': {'name': 'Mia', 'scores': [80, 90]},
    's02': {'name': 'Leo', 'scores': []},
}
for sid, record in students.items():
    if len(record['scores']) == 0:
        print(sid, record['name'], 'No grades')
    else:
        print(sid, record['name'], max(record['scores']))
