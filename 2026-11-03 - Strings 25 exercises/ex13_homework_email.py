# Strings - Exercise 13 (homework) - find, slicing
# An email with exactly one @ is given. Print the user (before the @) and the domain (after it),
# on separate lines.
# Input: anna@example.com  ->  Output: anna / example.com

email = input()
at = email.find("@")
print(email[:at])
print(email[at + 1:])
