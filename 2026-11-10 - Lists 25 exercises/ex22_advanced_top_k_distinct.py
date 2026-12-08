# Lists - Exercise 22 (advanced) - sorted, distinct
# Read n, k (1 <= k <= n) and n scores. Print at most k distinct values in descending order,
# counting repeats only once. Do not change the original list; set() is forbidden.
# Input: 8 3 / 8 3 8 5 7 7 2 9  ->  Output: [9, 8, 7]

values = [int(v) for v in input().split()]   # (unpacking a, b = ... comes in Lesson 13)
n = values[0]
k = values[1]
scores = [int(v) for v in input().split()]

result = []
for s in sorted(scores, reverse=True):     # sorted() gives a new list
    if s not in result:
        result.append(s)
    if len(result) == k:
        break
print(result)
