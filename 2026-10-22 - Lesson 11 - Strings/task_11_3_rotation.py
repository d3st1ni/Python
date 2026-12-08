# Lesson 11 - Task 11.3 (STRETCH+) - Rotation
# Ask for two words and say whether the second is a rotation of the first (python -> thonpy is a
# shift of 2). Print the shift or "Not a rotation".

a = input("First word: ")
b = input("Second word: ")

shift = -1
if len(a) == len(b):
    for k in range(len(a)):
        if a[k:] + a[:k] == b:
            shift = k
            break

if shift == -1:
    print("Not a rotation")
else:
    print("Shift:", shift)
