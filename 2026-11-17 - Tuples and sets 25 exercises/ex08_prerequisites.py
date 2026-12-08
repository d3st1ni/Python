# Tuples and Sets - Exercise 08 (class)
# Read the required skills on line 1 and the student's skills on line 2. Ignore case and
# extra spaces. Print whether they know all required ones, which are missing and which are extra (sorted).
# Input: python git / " python SQL python"  ->  Ready: False / Missing: ['git'] / Extra: ['sql']

required = set(input().lower().split())
known = set(input().lower().split())

print("Ready:", required <= known)
print("Missing:", sorted(required - known))
print("Extra:", sorted(known - required))
