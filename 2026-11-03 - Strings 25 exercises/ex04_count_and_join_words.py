# Strings - Exercise 04 (class) - split, join
# A line has one or more words; there may be several spaces between them or at the ends.
# Print the number of words, then the same words separated by |, with no spaces around them.
# Input: "  red   blue  green  "  ->  Output: 3 / red|blue|green

words = input().split()        # split() with no argument ignores repeated spaces
print(len(words))
print("|".join(words))
