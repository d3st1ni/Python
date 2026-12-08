# Dictionaries - Exercise 20 (advanced)
# With d = {"a": 1, "b": 2}, save view = d.keys() and a separate list of the keys. Read a new key
# and an integer value. Insert it, delete "a", then print the current keys through the view and the
# old list. The new key is different from a and b.
# Input: c 5  ->  ['b', 'c'] / ['a', 'b']

d = {"a": 1, "b": 2}
view = d.keys()             # dynamic view
snapshot = list(d.keys())   # fixed snapshot

key, value = input().split()
d[key] = int(value)
del d["a"]

print(list(view))           # the view reflects the changes
print(snapshot)             # the list does not
