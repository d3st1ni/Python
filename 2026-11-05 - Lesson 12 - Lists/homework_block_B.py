# Lesson 12 - Homework - Block B (STRETCH, 2 challenges)

# ---------------------------------------------------------------
# Question B1: Given a list of names, keep only those with at least 5 letters, keeping the order.
names = ['Ann', 'Maria', 'Kate', 'Elizabeth', 'Leo']
long_names = [name for name in names if len(name) >= 5]
print(long_names)    # ['Maria', 'Elizabeth']

# ---------------------------------------------------------------
# Question B2: Merge two already sorted lists of numbers into one sorted result using indexes and
# loops (no sorted()).
a = [1, 3, 7, 9]
b = [2, 3, 8]
merged = []
i = 0
j = 0
while i < len(a) and j < len(b):
    if a[i] <= b[j]:
        merged.append(a[i])
        i += 1
    else:
        merged.append(b[j])
        j += 1
merged.extend(a[i:])      # whatever is left of a
merged.extend(b[j:])      # whatever is left of b
print(merged)             # [1, 2, 3, 3, 7, 8, 9]
