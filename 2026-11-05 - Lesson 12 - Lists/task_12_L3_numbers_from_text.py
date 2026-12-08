# Lesson 12 - Task 12.L3 (STRETCH) - Numbers from text
# text = ' 12 -3 0 7 4 -8 '. First: split() -> integers. Then: square only the values
# that are positive and even -> 144, 16. Use two comprehensions.

text = ' 12 -3 0 7 4 -8 '

numbers = [int(p) for p in text.split()]
result = [n * n for n in numbers if n > 0 and n % 2 == 0]

print(numbers)   # [12, -3, 0, 7, 4, -8]
print(result)    # [144, 16]
