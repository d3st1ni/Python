# Lesson 11 - Task 11.2 (STRETCH) - Middle
# Ask for a word and print its middle character, or the TWO middle ones if the length is even.
# Then print the two halves separated by |.

w = input("Word: ")
n = len(w)

if n % 2 == 1:
    print("Middle:", w[n // 2])
else:
    print("Middle:", w[n // 2 - 1 : n // 2 + 1])
print(w[:n // 2] + "|" + w[n // 2:])
