# Lists - Exercise 11 (class) - Comprehension, copy
# Read n and n integers. Create a new list replacing negatives with zero (comprehension). From it
# take the unique positives in order of first appearance (no set/dict). Print the clean list, the
# unique ones, a sorted copy of the unique ones and the original list.
# Input: 9 / -2 5 2 5 0 -1 3 2 9
# Output: [0, 5, 2, 5, 0, 0, 3, 2, 9] / [5, 2, 3, 9] / [2, 3, 5, 9] / [-2, 5, 2, 5, 0, -1, 3, 2, 9]

n = int(input())
a = [int(v) for v in input().split()]

clean = [v if v >= 0 else 0 for v in a]
unique = []
for v in clean:
    if v > 0 and v not in unique:
        unique.append(v)

print(clean)
print(unique)
print(sorted(unique))
print(a)
