# Lists - Exercise 03 (class) - Loop, list
# Read n (n >= 1) and n temperatures. Count the values strictly greater than 20 and print the
# average with one decimal. Use a loop to count and add.
# Input: 5 / 18 22 20 17 25  ->  Output: 2 / 20.4

n = int(input())
temps = [int(x) for x in input().split()]

above = 0
total = 0
for t in temps:
    total += t
    if t > 20:
        above += 1
print(above)
print(f"{total / n:.1f}")
