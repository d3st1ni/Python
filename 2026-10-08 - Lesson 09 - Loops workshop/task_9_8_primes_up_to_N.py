# Lesson 9 - Task 9.8 (STRETCH)
# All primes from 2 to N on one line, and how many there are. Test with N = 50 (15 primes) and N = 100 (25).

limit = int(input("N: "))

count = 0
for n in range(2, limit + 1):
    is_prime = True
    for d in range(2, n):        # the test from 9.7
        if n % d == 0:
            is_prime = False
            break
    if is_prime:
        print(n, end=" ")
        count += 1
print()
print(f"{count} primes")
