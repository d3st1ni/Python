# Lesson 13 - Homework - Core (H1-H3)

# ---------------------------------------------------------------
# Question H1: Read a tuple. values = (8, 3, 8, 1, 5). Print the ends, values[1:4], how many 8s there are and
# the first index of 1. Show the tuple unchanged.
# Expected: Ends: 8, 5. Slice: (3, 8, 1). Count: 2. Index: 3.
values = (8, 3, 8, 1, 5)
print('Ends:', values[0], values[-1])
print('Slice:', values[1:4])
print('Count of 8:', values.count(8))
print('Index of 1:', values.index(1))
print('Tuple:', values)

# ---------------------------------------------------------------
# Question H2: Unique words. text = "red blue red green blue". Split into words. Report the total,
# the number of distinct words and the distinct words in alphabetical order.  Total: 5. Distinct: 3.
text = "red blue red green blue"
words = text.split()
distinct = set(words)
print('Total:', len(words))
print('Distinct:', len(distinct))
print('Words:', sorted(distinct))

# ---------------------------------------------------------------
# Question H3: Edit a guest set. Start with {"ann","bob"}. Add cy; update with bob and dan; discard
# eve; remove ann. Print in alphabetical order.  Expected: ["bob", "cy", "dan"].
guests = {"ann", "bob"}
guests.add("cy")
guests.update(["bob", "dan"])
guests.discard("eve")          # eve is not there: discard does not raise an error
guests.remove("ann")
print(sorted(guests))
