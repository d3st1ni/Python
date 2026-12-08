# Lesson 11 - Homework - Block C (the project, 1 task)

# ---------------------------------------------------------------
# Question 1: Finish Task 11.7 if you did not in class (see task_11_7_login_and_email.py), then
# "Clean the record": a line like "  anna PETROVA ; Anna.P@Mail.RU ; +7 999 123-45-67 " ->
# name in Title Case, email in lowercase with a validity flag, phone without spaces or dashes
# plus its digit count, and the login from 11.7.
line = input("Record: ")       # e.g.:   anna PETROVA ; Anna.P@Mail.RU ; +7 999 123-45-67
fields = line.split(";")

name = fields[0].strip().title()
email = fields[1].strip().lower()
phone = fields[2].strip().replace(" ", "").replace("-", "")

at = email.find("@")
valid = (email.count("@") == 1 and at > 0 and "." in email[at + 1:]
         and not email.endswith(".") and " " not in email)

digits = 0
for ch in phone:
    if ch.isdigit():
        digits += 1

parts = name.lower().split()
login = parts[0][0] + "." + parts[-1]

print("Name:", name)
print("Email:", email, "| valid:", valid)
print("Phone:", phone, "| digits:", digits)
print("Login:", login)
