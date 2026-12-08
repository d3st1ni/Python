# Tuples and Sets - Exercise 24 (advanced)
# Read required, optional and known skills on three lines. A candidate is ready only if
# they know ALL required skills and AT LEAST ONE optional one. Print whether ready, the missing required ones
# and whether they have any optional one. Ignore case.
# Input: python git / sql linux / python sql  ->  Ready: False / Missing: ['git'] / Has optional: True

required = set(input().lower().split())
optional = set(input().lower().split())
known = set(input().lower().split())

has_optional = not optional.isdisjoint(known)
print("Ready:", required <= known and has_optional)
print("Missing:", sorted(required - known))
print("Has optional:", has_optional)
