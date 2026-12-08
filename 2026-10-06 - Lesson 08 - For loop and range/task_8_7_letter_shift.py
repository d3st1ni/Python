# Lesson 8 - Task 8.7 - Letter shift
# Ask for a lowercase word and a shift 1-25. Print the word with each letter moved
# forward, wrapping z -> a. Anything that is not a letter stays the same.
# (ord('a') == 97, chr(97) == 'a')
# Check: "hello", 3 -> "khoor" · "xyz", 3 -> "abc" · "a-b", 1 -> "b-c"

word = input("Word (lowercase): ")
shift = int(input("Shift (1-25): "))

result = ""
for ch in word:
    if "a" <= ch <= "z":
        result += chr((ord(ch) - 97 + shift) % 26 + 97)
    else:
        result += ch
print(result)
