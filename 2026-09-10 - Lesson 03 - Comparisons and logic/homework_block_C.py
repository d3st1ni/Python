# Lesson 3 - Homework - Block C (1 mandatory + 1 bonus)

# ---------------------------------------------------------------
# Question 1 (mandatory): "Scholarship checker": average grade, attendance %, is_athlete (yes/no)
# -> print eligible = (grade >= 4.5 and attendance >= 80) or (athlete and grade >= 4.0),
# plus two more booleans of your own.
grade = float(input("Average grade: "))
attendance = float(input("Attendance %: "))
is_athlete = input("Athlete? (yes/no): ") == "yes"

eligible = (grade >= 4.5 and attendance >= 80) or (is_athlete and grade >= 4.0)
excellent = grade >= 4.8 and attendance >= 95          # my own boolean 1
at_risk = grade < 3.0 or attendance < 50               # my own boolean 2
print(f"Eligible:  {eligible}")
print(f"Excellent: {excellent}")
print(f"At risk:   {at_risk}")

# ---------------------------------------------------------------
# Question 2 (bonus): Write 5 expressions whose result differs with and without parentheses,
# and explain each in a comment.
print(2 + 3 * 4, (2 + 3) * 4)              # 14 vs 20: * goes before +
print(-2 ** 2, (-2) ** 2)                  # -4 vs 4: ** goes before the minus sign
print(10 - 4 - 3, 10 - (4 - 3))            # 3 vs 9: subtraction goes left to right
print(True or False and False, (True or False) and False)   # True vs False: and goes before or
print(not 1 == 2, (not 1) == 2)            # True vs False: not is applied after ==
