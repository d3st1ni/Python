# Dictionaries - Exercise 16 (homework)
# With a = {"pen": 2, "book": 1} and b = {"book": 3, "bag": 5}, build a third dictionary adding the
# quantities of shared products. Print the result, then a and b unchanged.
# No input  ->  {'pen': 2, 'book': 4, 'bag': 5} / {'pen': 2, 'book': 1} / {'book': 3, 'bag': 5}

a = {"pen": 2, "book": 1}
b = {"book": 3, "bag": 5}

result = a.copy()
for product, quantity in b.items():
    result[product] = result.get(product, 0) + quantity

print(result)
print(a)
print(b)
