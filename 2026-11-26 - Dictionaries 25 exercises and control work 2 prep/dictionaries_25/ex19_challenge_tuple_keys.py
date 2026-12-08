# Dictionaries - Exercise 19 (advanced) - Tuple keys
# Read n >= 0 and then n lines "row seat" (integers). Use tuple keys (row, seat) and the number of
# bookings as the value. Print the number of distinct seats, then the repeated seats with their
# number of bookings, in insertion order.
# Input: 5 / 1 2 / 1 3 / 1 2 / 2 1 / 1 2  ->  3 / (1, 2) 3

n = int(input())
bookings = {}
for i in range(n):
    row, seat = [int(v) for v in input().split()]
    key = (row, seat)
    bookings[key] = bookings.get(key, 0) + 1

print(len(bookings))
for seat, count in bookings.items():
    if count > 1:
        print(seat, count)
