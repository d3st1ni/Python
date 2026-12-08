# Lesson 9 - Homework - Block B (for a higher grade, 2 tasks)

# ---------------------------------------------------------------
# Question 1: Twin primes below 100: print every pair (p, p + 2) where both are prime:
# (3, 5), (5, 7), (11, 13) ...
for p in range(2, 98):
    p_prime = True
    for d in range(2, p):
        if p % d == 0:
            p_prime = False
            break
    q = p + 2
    q_prime = True
    for d in range(2, q):
        if q % d == 0:
            q_prime = False
            break
    if p_prime and q_prime:
        print(f"({p}, {q})", end=" ")
print()

# ---------------------------------------------------------------
# Question 2: Number pyramid: row k prints 1 2 ... k ... 2 1, centred: 1 / 121 / 12321
n = int(input("Height: "))
for k in range(1, n + 1):
    print(" " * (n - k), end="")
    for i in range(1, k + 1):
        print(i, end="")
    for i in range(k - 1, 0, -1):
        print(i, end="")
    print()
