# Lesson 6 - Task 6.6 - Password strength
# Ask for a password and print weak / medium / strong: fewer than 8 characters is weak;
# 8+ with an uppercase letter OR a non-letter character (digit, symbol) is medium;
# 8+ with both is strong. Empty input is invalid.
# Hints: there is an uppercase letter if p != p.lower(); there is a non-letter if not p.isalpha().

p = input("Password: ")

if len(p) == 0:
    print("Invalid: empty password")
else:
    has_upper = p != p.lower()
    has_non_letter = not p.isalpha()
    if len(p) < 8:
        print("weak")
    elif has_upper and has_non_letter:
        print("strong")
    elif has_upper or has_non_letter:
        print("medium")
    else:
        print("weak")      # 8+ but only lowercase letters
