# Lesson 8 - Task 8.6 - Password check v2
# Ask for a password; loop over it to set three booleans: has_upper, has_digit and
# has_symbol (anything that is not a letter, digit or space). Then: strong if all three and 8+
# characters; medium if two; otherwise weak.

password = input("Password: ")

has_upper = False
has_digit = False
has_symbol = False
for ch in password:
    if ch.isalpha() and ch == ch.upper():     # an uppercase letter
        has_upper = True
    elif ch.isdigit():
        has_digit = True
    elif not ch.isalpha() and ch != " ":
        has_symbol = True

score = has_upper + has_digit + has_symbol      # True counts as 1, False as 0
if score == 3 and len(password) >= 8:
    print("strong")
elif score >= 2:
    print("medium")
else:
    print("weak")
