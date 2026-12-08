# Lesson 11 - Task 11.7 (Mini-project) - "Login & Email"
# Ask for a full name (maybe with extra spaces and any case) and an email. Build a login:
# first letter of the first name + "." + last name, all lowercase: "  Anna  Petrova " -> a.petrova.
# Decide whether the email is valid: exactly one @, something before it, a dot somewhere after it,
# no trailing dot and no spaces. Print the login, True/False for the email and, if valid, the domain.

full_name = input("Full name: ")
email = input("Email: ")

parts = full_name.strip().lower().split()
login = parts[0][0] + "." + parts[-1]

at = email.find("@")
one_at = email.count("@") == 1
something_before = at > 0
dot_after = "." in email[at + 1:]
no_trailing_dot = not email.endswith(".")
no_spaces = " " not in email
valid = one_at and something_before and dot_after and no_trailing_dot and no_spaces

print("Login:", login)
print("Email valid:", valid)
if valid:
    print("Domain:", email[at + 1:])
