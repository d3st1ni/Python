# Lesson 8 - Task 8.8 (Mini-project) - "Text Statistics"
# Ask for a line of text and print: total characters; letters, digits and others; number of words
# (count the spaces, assuming single spaces); the longest word and its length;
# and a histogram with one line per vowel, e.g. "a: ***".
# Everything with loops: no .count() or .split() yet.

text = input("Text: ")

letters = 0
digits = 0
other = 0
spaces = 0
current = ""
longest = ""
for ch in text:
    if ch.isalpha():
        letters += 1
    elif ch.isdigit():
        digits += 1
    else:
        other += 1

    if ch == " ":
        spaces += 1
        if len(current) > len(longest):
            longest = current
        current = ""
    else:
        current += ch
if len(current) > len(longest):        # the last word does not end with a space
    longest = current

words = spaces + 1 if len(text) > 0 else 0

print(f"Characters: {len(text)}")
print(f"Letters: {letters}  Digits: {digits}  Other: {other}")
print(f"Words: {words}")
print(f"Longest: {longest} ({len(longest)})")
for v in "aeiou":
    count = 0
    for ch in text.lower():
        if ch == v:
            count += 1
    print(v + ": " + "*" * count)
