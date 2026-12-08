# Lesson 11 - Task 11.4 (CORE) - Tidy a sentence
# Ask for a sentence (it may have spaces around it). Print it without the outer spaces, with the
# first letter capitalised and a full stop at the end if it has none. Then print the number of words,
# the number of vowels and the position of the word "text" (-1 if it is not there).
# Expected: "Python makes text easy to handle." · Words: 6 · Vowels: 9 · 'text' at: 13

s = input("Sentence: ")
s = s.strip()
s = s[0].upper() + s[1:]
if not s.endswith("."):
    s = s + "."
print(s)
print("Words:", len(s.split()))
low = s.lower()
vowels = low.count("a") + low.count("e") + low.count("i") + low.count("o") + low.count("u")
print("Vowels:", vowels)
print("'text' at:", s.find("text"))
