# Lesson 2 - Task 2.4
# Three test scores: 78, 91 and 85. Print the average, then the average rounded down with //.
# Compare the two results and their types.

s1 = 78
s2 = 91
s3 = 85
total = s1 + s2 + s3

average = total / 3
average_floor = total // 3

print(f"Average: {average}", type(average))          # 84.666... float
print(f"Average (//): {average_floor}", type(average_floor))  # 84 int
