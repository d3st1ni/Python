# Tuples and Sets - Exercise 22 (advanced) - Sets, comparison
# Read n sessions "name start end" with integer times and start < end. Each interval is [start, end),
# so touching at an end is NOT overlapping. Print the list of pairs of overlapping sessions,
# in pair order (i < j).
# Input: 4 / A 9 11 / B 10 12 / C 12 13 / D 9 10  ->  Overlaps: [('A', 'B'), ('A', 'D')]

n = int(input())
sessions = []
for i in range(n):
    name, start, end = input().split()
    sessions.append((name, int(start), int(end)))

overlaps = []
for i in range(n):
    for j in range(i + 1, n):
        name1, s1, e1 = sessions[i]
        name2, s2, e2 = sessions[j]
        if s1 < e2 and s2 < e1:
            overlaps.append((name1, name2))
print("Overlaps:", overlaps)
