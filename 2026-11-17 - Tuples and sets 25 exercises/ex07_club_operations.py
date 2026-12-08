# Tuples and Sets - Exercise 07 (class) - Set operations
# Read two lines of names: club A and club B. Print, sorted, the members of either club, of
# both, only A, only B and exactly one. Use |, &, - and ^.
# Input: ann bob dan / bob eve

a = set(input().split())
b = set(input().split())

print("Either:", sorted(a | b))
print("Both:", sorted(a & b))
print("A only:", sorted(a - b))
print("B only:", sorted(b - a))
print("Exactly one:", sorted(a ^ b))
