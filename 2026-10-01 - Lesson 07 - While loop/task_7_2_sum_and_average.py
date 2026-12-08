# Lesson 7 - Task 7.2 - Sum and average
# Ask for n and add 1 + 2 + ... + n; print the sum and the average with 2 decimals.
# Handle n <= 0 with an if before the loop.

n = int(input("n: "))

if n <= 0:
    print("n must be positive")
else:
    total = 0               # accumulator, created BEFORE the loop
    i = 1
    while i <= n:
        total += i
        i += 1
    print(f"Sum: {total}")
    print(f"Average: {total / n:.2f}")
