# Tuples and Sets - Exercise 19 (advanced) - Sets, subsets
# Read n groups (n >= 0). Each following line has the names of one group. Print, sorted, the names
# that are in at least one group and in ALL groups. If n = 0, both results are empty.
# Input: 3 / ann bob cy / bob cy dan / bob cy eve
# Output: Any: ['ann', 'bob', 'cy', 'dan', 'eve'] / Every: ['bob', 'cy']

n = int(input())
any_group = set()
every_group = set()
for i in range(n):
    group = set(input().split())
    any_group |= group
    if i == 0:
        every_group = group.copy()
    else:
        every_group &= group

print("Any:", sorted(any_group))
print("Every:", sorted(every_group))
