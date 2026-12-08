# Lesson 9 - Task 9.9 (STRETCH+) - Prime factorisation
# 360 -> 2 2 2 3 3 5. Divide by the smallest d that divides n; move on to d + 1 when it no longer
# divides. Stop when n reaches 1.

n = int(input("Number: "))

d = 2
while n > 1:
    while n % d == 0:
        print(d, end=" ")
        n //= d
    d += 1
print()
