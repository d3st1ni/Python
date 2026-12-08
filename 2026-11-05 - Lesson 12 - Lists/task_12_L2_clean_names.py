# Lesson 12 - Task 12.L2 (STRETCH) - Clean the names
# ['  ann ', '', ' BOB', '   ', ' eve  ']: strip each name, drop the empty ones and convert to
# uppercase. One single comprehension -> ['ANN', 'BOB', 'EVE'].

names = ['  ann ', '', ' BOB', '   ', ' eve  ']

clean = [name.strip().upper() for name in names if name.strip() != '']
print(clean)
