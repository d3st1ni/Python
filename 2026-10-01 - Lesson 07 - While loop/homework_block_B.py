# Lesson 7 - Homework - Block B (intermediate, 3 tasks)

# ---------------------------------------------------------------
# Question 1: Savings goal: monthly deposit and yearly interest % -> how many months to reach
# a target; also print the final balance.
deposit = float(input("Deposit per month: "))
yearly = float(input("Interest % per year: "))
target = float(input("Target: "))
balance = 0
months = 0
while balance < target:
    balance += deposit
    balance += balance * yearly / 100 / 12     # that month's interest
    months += 1
print(f"Months: {months}, final balance: {balance:,.2f}")

# ---------------------------------------------------------------
# Question 2: Collatz: start at n; while n != 1, do n // 2 if even or 3n + 1 if odd;
# count the steps (try 27: it takes 111).
n = int(input("Collatz start: "))
steps = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    steps += 1
print(f"Steps: {steps}")

# ---------------------------------------------------------------
# Question 3: Password door: ask for a password until it matches the stored one or
# 5 attempts are used up; lock with a message.
stored = "python2026"
attempts = 0
while attempts < 5:
    attempt = input("Password: ")
    attempts += 1
    if attempt == stored:
        print("Access granted")
        break
    print(f"Wrong, {5 - attempts} attempts left")
if attempts == 5 and attempt != stored:
    print("Locked out!")
