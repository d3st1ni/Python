# Lesson 8 - Task 8.5 - Letter report
# Ask for a sentence and print the number of vowels, consonants, digits and spaces.
# Letters of any case count: compare in lowercase.

text = input("Sentence: ")

vowels = 0
consonants = 0
digits = 0
spaces = 0
for ch in text.lower():
    if ch in "aeiou":
        vowels += 1
    elif ch.isalpha():
        consonants += 1
    elif ch.isdigit():
        digits += 1
    elif ch == " ":
        spaces += 1

print(f"Vowels: {vowels}  Consonants: {consonants}  Digits: {digits}  Spaces: {spaces}")
