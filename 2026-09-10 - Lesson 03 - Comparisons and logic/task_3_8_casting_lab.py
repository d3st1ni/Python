# Lesson 3 - Task 3.8
# Casting lab: for the strings "42", "3.7", "0" and "" print int(), float() and bool()
# of each where possible. Mark every line that would crash with a comment instead of running it.

# "42"
print(int("42"), float("42"), bool("42"))      # 42 42.0 True

# "3.7"
# print(int("3.7"))                            # ValueError: int() does not accept decimals in text
print(int(float("3.7")), float("3.7"), bool("3.7"))   # 3 3.7 True

# "0"
print(int("0"), float("0"), bool("0"))         # 0 0.0 True  ("0" is not empty!)

# ""
# print(int(""))                               # ValueError: empty text
# print(float(""))                             # ValueError: empty text
print(bool(""))                                # False: the empty string is falsy
