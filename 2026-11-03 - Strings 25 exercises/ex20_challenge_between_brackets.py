# Strings - Exercise 20 (challenge) - find, slicing
# A string with exactly one pair of brackets [ and ] is given. Print the text between them
# (without the brackets).
# Input: Message: [hello world]!  ->  Output: hello world

s = input()
start = s.find("[")
end = s.find("]")
print(s[start + 1:end])
