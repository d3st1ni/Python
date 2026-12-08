# Strings - Exercise 18 (challenge) - Slicing
# A string without spaces and an integer k are given, with 0 <= 2k <= length. Keep the first k and the last k
# characters and replace all the middle ones with asterisks.
# Input: secretword / 2  ->  Output: se******rd

s = input()
k = int(input())
middle = len(s) - 2 * k
print(s[:k] + "*" * middle + s[len(s) - k:])     # s[len(s)-k:] also works with k = 0
