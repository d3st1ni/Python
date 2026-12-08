# Lesson 4 - Mini-quiz: predict the output (10 questions)
# Each question has the code and, in the comment, the answer you had to write on paper.

# Q1
print(7 // 2, 7 % 2)              # 3 1
# Q2
print(2 + 3 * 2 ** 2)             # 14  (2 ** 2 = 4, 3 * 4 = 12, 2 + 12)
# Q3
print(10 / 5)                     # 2.0  (/ always returns a float)
# Q4
print("5" + "3")                  # 53  (text is joined, numbers are not added)
# Q5
print(round(2.5), round(3.5))     # 2 4  (rounding to the nearest even number)
# Q6
print(f"{1234.5678:,.2f}")        # 1,234.57
# Q7
print(-7 // 2)                    # -4  (// rounds towards minus infinity)
# Q8
print(5 > 3 and 2 > 4 or not False)   # True  ((True and False) or True)
# Q9
print(bool("0"), bool(0))         # True False
# Q10
a = 5
a += 3
a *= 2
print(a)                          # 16
