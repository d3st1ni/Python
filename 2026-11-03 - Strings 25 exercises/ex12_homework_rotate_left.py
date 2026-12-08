# Strings - Exercise 12 (homework) - Slicing
# A string s and an integer k (0 <= k <= length of s) are given. Do a circular shift of the
# string k characters to the left.
# Input: algorithm / 3  ->  Output: orithmalg

s = input()
k = int(input())
print(s[k:] + s[:k])
