# Lists - Exercise 17 (homework) - pop, insert
# Read n (n >= 1), a list and valid indexes i and j (0 to n-1). Move the element that was at
# index i to the final position j using pop() and insert(). Print the list.
# Input: 5 / 10 20 30 40 50 / 1 3  ->  Output: [10, 30, 40, 20, 50]

n = int(input())
a = [int(v) for v in input().split()]
values = [int(v) for v in input().split()]   # (unpacking a, b = ... comes in Lesson 13)
i = values[0]
j = values[1]

item = a.pop(i)
a.insert(j, item)
print(a)
