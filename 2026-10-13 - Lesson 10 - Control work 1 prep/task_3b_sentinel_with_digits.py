# Lesson 10 - Control Work 1 Prep - Task 3 (version like the real one)
# "The real task: the per-number work is a digit loop with // and % (as in Lessons 7 and 9),
# and the summary has three values."
# Ask for numbers until 0 is entered. For each number print the sum of its digits.
# At the end: how many numbers, the total digit sum and the largest digit sum.

count = 0
all_digits = 0
best = 0
while True:
    n = int(input("Number (0 to stop): "))
    if n == 0:
        break
    count += 1
    m = n if n > 0 else -n       # we work with the absolute value
    digit_sum = 0
    while m > 0:                 # inner digit loop
        digit_sum += m % 10
        m //= 10
    print(f"{n}: digit sum {digit_sum}")
    all_digits += digit_sum
    if digit_sum > best:
        best = digit_sum
print(f"Numbers: {count}, total of digit sums: {all_digits}, best digit sum: {best}")
