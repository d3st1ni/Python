# Tuples and Sets - Exercise 10 (class) - Tuples as set elements
# Read n and n pairs (row, seat). Represent each seat as a tuple and use a set to detect
# repeated bookings. Print how many unique seats there are, the sorted list of those booked at least
# twice and the number of EXTRA bookings.
# Input: 6 / 1 2 / 1 3 / 1 2 / 2 1 / 1 3 / 1 3
# Output: Unique seats: 3 / Repeated: [(1, 2), (1, 3)] / Extra bookings: 3

n = int(input())
seen = set()
repeated = set()
for i in range(n):
    row, seat = [int(v) for v in input().split()]
    key = (row, seat)
    if key in seen:
        repeated.add(key)
    seen.add(key)

print("Unique seats:", len(seen))
print("Repeated:", sorted(repeated))
print("Extra bookings:", n - len(seen))
