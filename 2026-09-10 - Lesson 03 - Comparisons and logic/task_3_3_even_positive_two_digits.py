# Lesson 3 - Task 3.3
# Ask for a whole number n. Print whether it is even, whether it is positive, and whether it has exactly two digits.

n = int(input("Whole number: "))

print(f"Even: {n % 2 == 0}")
print(f"Positive: {n > 0}")
print(f"Two digits: {10 <= n <= 99}")    # we ignore negatives
