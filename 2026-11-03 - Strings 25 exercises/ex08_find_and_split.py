# Strings - Exercise 08 (class) - find, slicing
# A string s and a non-empty substring part are given. Find its first occurrence in s. If found, print
# the index, the text before it and the text after it (each on its own line). Otherwise print only -1.
# Input: programming / ram  ->  Output: 4 / prog / ming

s = input()
part = input()

i = s.find(part)
if i == -1:
    print(-1)
else:
    print(i)
    print(s[:i])
    print(s[i + len(part):])
