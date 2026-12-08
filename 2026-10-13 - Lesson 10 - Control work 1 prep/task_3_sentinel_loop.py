# Lesson 10 - Control Work 1 Prep - Part B - Task 3 (3 points): loop until a sentinel + summary
# Example: ask for numbers until a negative one. For each, say whether it is a multiple of 3. At the end print
# how many numbers there were, their sum and the largest.
# Example: 6, 9, -1 -> "6 multiple of 3", "9 multiple of 3", "Count 2, sum 15, max 9"

count = total = largest = 0
while True:
    n = int(input("Number: "))
    if n < 0:
        break                    # the sentinel is NOT processed
    count += 1
    total += n
    if n > largest:
        largest = n
    print(n, "multiple of 3" if n % 3 == 0 else "no")
print(f"Count {count}, sum {total}, max {largest}")
