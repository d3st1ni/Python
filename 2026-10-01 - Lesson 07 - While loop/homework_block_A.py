# Lesson 7 - Homework - Block A (basic, 5 tasks)

# ---------------------------------------------------------------
# Question 1: Print all even numbers from 2 to 50 on one line (print with end=" ").
n = 2
while n <= 50:
    print(n, end=" ")
    n += 2
print()

# ---------------------------------------------------------------
# Question 2: Factorial of n with a product accumulator; reject n < 0.
n = int(input("n for factorial: "))
if n < 0:
    print("Invalid: n must be >= 0")
else:
    product = 1            # products start at 1
    i = 1
    while i <= n:
        product *= i
        i += 1
    print(f"{n}! = {product}")

# ---------------------------------------------------------------
# Question 3: Reverse a whole number using // and % (1234 -> 4321).
n = int(input("Number to reverse: "))
reversed_n = 0
while n > 0:
    reversed_n = reversed_n * 10 + n % 10
    n //= 10
print(f"Reversed: {reversed_n}")

# ---------------------------------------------------------------
# Question 4: Print the squares 1, 4, 9 ... while they are below 500; then how many there were.
i = 1
count = 0
while i * i < 500:
    print(i * i, end=" ")
    count += 1
    i += 1
print()
print(f"{count} squares")

# ---------------------------------------------------------------
# Question 5: Ask for numbers until the user enters a negative one; print how many and the largest.
count = 0
largest = 0
while True:
    x = int(input("Number (negative to stop): "))
    if x < 0:
        break
    count += 1
    if count == 1 or x > largest:
        largest = x
if count == 0:
    print("No numbers")
else:
    print(f"Count: {count}, largest: {largest}")
