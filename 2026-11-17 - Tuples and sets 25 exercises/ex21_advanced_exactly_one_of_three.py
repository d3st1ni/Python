# Tuples and Sets - Exercise 21 (advanced) - Set comprehension
# Read three groups of names. Print the people who belong to EXACTLY ONE of the three groups and
# those who belong to ALL THREE. Do not confuse a ^ b ^ c with "exactly one".
# Input: ann bob / bob cy / bob dan  ->  Exactly one: ['ann', 'cy', 'dan'] / All three: ['bob']

a = set(input().split())
b = set(input().split())
c = set(input().split())

everyone = a | b | c
exactly_one = {p for p in everyone if (p in a) + (p in b) + (p in c) == 1}

print("Exactly one:", sorted(exactly_one))
print("All three:", sorted(a & b & c))
