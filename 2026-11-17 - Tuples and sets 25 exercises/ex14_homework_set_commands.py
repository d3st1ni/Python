# Tuples and Sets - Exercise 14 (homework)
# Read the initial names and then n command lines: ADD name; DISCARD name; REMOVE name;
# HAS name. REMOVE always refers to an existing name. Print a boolean for each HAS and the
# final set in alphabetical order.
# Input: red blue / 5 / ADD green / ADD red / DISCARD orange / REMOVE blue / HAS green
# Output: HAS green: True / Final: ['green', 'red']

names = set(input().split())
n = int(input())
for i in range(n):
    command, name = input().split()
    if command == "ADD":
        names.add(name)
    elif command == "DISCARD":
        names.discard(name)
    elif command == "REMOVE":
        names.remove(name)
    elif command == "HAS":
        print(f"HAS {name}: {name in names}")
print("Final:", sorted(names))
