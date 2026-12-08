# Strings - Exercise 24 (challenge) - Indexing, loop
# A non-empty string is given. Replace each maximal group of equal consecutive characters with the character
# and the group length. For example, aaabb becomes a3b2.
# Input: aaabbcccc  ->  Output: a3b2c4

s = input()

result = ""
current = s[0]
run = 0
for ch in s:
    if ch == current:
        run += 1
    else:
        result += current + str(run)
        current = ch
        run = 1
result += current + str(run)
print(result)
