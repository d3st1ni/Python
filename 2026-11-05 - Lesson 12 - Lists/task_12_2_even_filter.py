# Lesson 12 - Task 12.2 (STRETCH) - Even-number filter
# From 5, 8, 11, 14, 17, 20 build a NEW list with only the even numbers. Do not change the original.

data = [5, 8, 11, 14, 17, 20]

evens = []
for x in data:
    if x % 2 == 0:
        evens.append(x)

print(data)     # [5, 8, 11, 14, 17, 20]  unchanged
print(evens)    # [8, 14, 20]
