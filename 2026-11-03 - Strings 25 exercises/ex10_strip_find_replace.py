# Strings - Exercise 10 (class) - strip, find, replace
# Three lines: a text that may have spaces at the ends, a non-empty substring old and a
# non-empty substring new. First strip the text. Print the index of the first
# occurrence of old in the clean text (or -1), then the text after replacing all occurrences.
# Input: "  abracadabra  " / abra / X  ->  Output: 0 / XcadX

text = input().strip()
old = input()
new = input()
print(text.find(old))
print(text.replace(old, new))
