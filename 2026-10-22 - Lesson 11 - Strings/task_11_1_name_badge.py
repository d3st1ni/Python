# Lesson 11 - Task 11.1 (CORE) - Name badge
# Ask for a full name and print, each on its own labelled line: the first letter, the last,
# the length, the first three characters, the last three, the name reversed and every second one.
# Expected for "Anna Petrova": A · a · 12 · Ann · ova · avorteP annA · An erv

name = input("Full name: ")

print("First letter:", name[0])
print("Last letter:", name[-1])
print("Length:", len(name))
print("First three:", name[:3])
print("Last three:", name[-3:])
print("Reversed:", name[::-1])
print("Every second:", name[::2])
