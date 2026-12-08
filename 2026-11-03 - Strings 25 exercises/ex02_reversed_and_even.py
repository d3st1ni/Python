# Strings - Exercise 02 (class) - Slicing
# A non-empty string is given. Print it reversed and, on the next line, the characters with
# indexes 0, 2, 4, ... (starting from zero).
# Input: abcdefg  ->  Output: gfedcba / aceg

s = input()
print(s[::-1])
print(s[::2])
