# Strings - Exercise 16 (homework) - find, loop
# A string s and a non-empty substring part are given. Count all occurrences of part in s,
# including overlapping ones.
# Input: aaaaa / aa  ->  Output: 4

s = input()
part = input()

count = 0
pos = s.find(part)
while pos != -1:
    count += 1
    pos = s.find(part, pos + 1)    # +1 (and not + len(part)) to allow overlaps
print(count)
