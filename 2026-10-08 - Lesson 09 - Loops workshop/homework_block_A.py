# Lesson 9 - Homework - Block A (everyone, 3 tasks)

# ---------------------------------------------------------------
# Question 1: Addition table 1-5 with a header row (like 9.1, but with +).
print("   ", end="")
for c in range(1, 6):
    print(f"{c:3}", end="")
print()
for r in range(1, 6):
    print(f"{r:3}", end="")
    for c in range(1, 6):
        print(f"{r + c:3}", end="")
    print()

# ---------------------------------------------------------------
# Question 2: Number triangle: row k prints 1 2 ... k
n = int(input("Rows: "))
for k in range(1, n + 1):
    for i in range(1, k + 1):
        print(i, end=" ")
    print()

# ---------------------------------------------------------------
# Question 3: Prime or not, repeated: ask for numbers until 0 is entered; reuse the test from 9.7.
while True:
    n = int(input("Number (0 to stop): "))
    if n == 0:
        break
    if n < 2:
        print(n, "is not prime")
        continue
    found = 0
    for d in range(2, n):
        if n % d == 0:
            found = d
            break
    if found == 0:
        print(n, "is prime")
    else:
        print(n, "is not prime — divisible by", found)
