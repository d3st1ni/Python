# Lesson 11 - Homework - Block A (everyone, 3 tasks)

# ---------------------------------------------------------------
# Question 1: Ends and middle: for a word print the first + last letter together, the word
# without them, and whether it is a palindrome (slice compared with the original).
w = input("Word: ")
print("Ends:", w[0] + w[-1])
print("Without ends:", w[1:-1])
print("Palindrome:", w == w[::-1])

# ---------------------------------------------------------------
# Question 2: snake_case: turn "  Hello Big World  " into hello_big_world with strip, replace and lower,
# in a single method chain.
text = "  Hello Big World  "
print(text.strip().replace(" ", "_").lower())

# ---------------------------------------------------------------
# Question 3: Date format: dd.mm.yyyy -> yyyy-mm-dd using split(".") and indexes.
date = input("Date (dd.mm.yyyy): ")
parts = date.split(".")
print(parts[2] + "-" + parts[1] + "-" + parts[0])
