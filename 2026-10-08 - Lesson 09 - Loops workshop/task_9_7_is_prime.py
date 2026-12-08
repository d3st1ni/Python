# Lesson 9 - Task 9.7 (CORE) - Prime numbers
# Ask for a whole number n >= 2 and print "n is prime" or "n is not prime - divisible by d", where d
# is the SMALLEST divisor found. Test with 2, 9, 13, 91, 97.
# Expected: 9 -> divisible by 3 · 91 -> divisible by 7 · 97 -> prime

n = int(input("Number: "))

found = 0               # smallest divisor, 0 = none yet
for d in range(2, n):
    if n % d == 0:
        found = d
        break           # no need to keep searching

if found == 0:
    print(n, "is prime")
else:
    print(n, "is not prime — divisible by", found)
