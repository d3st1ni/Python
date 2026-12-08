# Lesson 11 - Task 11.6 (STRETCH+) - Cipher with find
# With alphabet = "abc...xyz", shift each lowercase letter of a word k positions using
# alphabet.find(ch) and alphabet[(i + k) % 26]; other characters stay the same.

alphabet = "abcdefghijklmnopqrstuvwxyz"
word = input("Word: ")
k = int(input("Shift: "))

result = ""
for ch in word:
    i = alphabet.find(ch)
    if i == -1:                  # not a lowercase letter
        result += ch
    else:
        result += alphabet[(i + k) % 26]
print(result)
