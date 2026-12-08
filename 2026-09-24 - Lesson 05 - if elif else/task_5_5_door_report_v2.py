# Lesson 5 - Task 5.5 - Door report v2
# Take the Eligibility Checker from Lesson 3 and print messages instead of booleans:
# "Welcome!", "Show your ID, please" or "Sorry, 18+ only".
# Age first (too young?), then ID.

age = int(input("Age: "))
has_id = input("Has ID? (yes/no): ") == "yes"

if age < 18:
    print("Sorry, 18+ only")       # a 16-year-old with ID also gets this message
elif not has_id:
    print("Show your ID, please")
else:
    print("Welcome!")
