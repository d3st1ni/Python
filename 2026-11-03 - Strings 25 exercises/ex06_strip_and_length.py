# Strings - Exercise 06 (class) - strip
# A string with at least one non-space character is given; it may have spaces at the start and the
# end. Remove only the spaces at the ends (inner ones stay), print the result and on the
# next line its length.
# Input: "  hello   world  "  ->  Output: "hello   world" / 13

s = input().strip()
print(s)
print(len(s))
