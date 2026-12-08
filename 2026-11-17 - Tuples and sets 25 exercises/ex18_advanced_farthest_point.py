# Tuples and Sets - Exercise 18 (advanced) - Tuples, data
# Read n >= 1 records "name x y" with integer coordinates. With tuples, find the point with the largest
# Manhattan distance |x| + |y| from the origin. On a tie, the FIRST. Do not sort.
# Input: 4 / A 2 1 / B -3 0 / C 2 4 / D -4 -2  ->  Farthest: C / Distance: 6

n = int(input())
points = []
for i in range(n):
    name, x, y = input().split()
    points.append((name, int(x), int(y)))

best_name = ""
best_distance = -1
for name, x, y in points:
    distance = abs(x) + abs(y)
    if distance > best_distance:
        best_name, best_distance = name, distance

print("Farthest:", best_name)
print("Distance:", best_distance)
