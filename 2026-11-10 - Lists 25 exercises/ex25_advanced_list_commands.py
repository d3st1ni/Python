# Lists - Exercise 25 (advanced) - Commands, mutation, copy
# Read n titles without spaces and then q commands: ADD title, REMOVE title, MOVE i j, SORT.
# ADD appends at the end, REMOVE removes the first match, MOVE takes element i to the final position
# j (zero-based) and SORT sorts alphabetically. All commands are valid. Print the final list
# and the original; save the original by copying it.
# Input: 3 / Coco Soul Up / 5 / ADD Luca / MOVE 3 1 / REMOVE Soul / ADD Encanto / SORT
# Output: ['Coco', 'Encanto', 'Luca', 'Up'] / ['Coco', 'Soul', 'Up']

n = int(input())
titles = input().split()
original = titles.copy()

q = int(input())
for step in range(q):
    parts = input().split()
    if parts[0] == "ADD":
        titles.append(parts[1])
    elif parts[0] == "REMOVE":
        titles.remove(parts[1])
    elif parts[0] == "MOVE":
        item = titles.pop(int(parts[1]))
        titles.insert(int(parts[2]), item)
    elif parts[0] == "SORT":
        titles.sort()

print(titles)
print(original)
