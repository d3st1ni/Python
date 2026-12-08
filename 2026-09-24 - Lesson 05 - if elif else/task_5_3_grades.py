# Lesson 5 - Task 5.3
# Grade converter: score 0-100 -> A (90+), B (75+), C (60+), F.
# Scores outside 0-100 must print "Invalid score".
# Test: 95 -> A, 75 -> B, 59 -> F, -3 -> Invalid score, 101 -> Invalid score

score = int(input("Score: "))

if score < 0 or score > 100:
    print("Invalid score")
elif score >= 90:
    print("A")
elif score >= 75:
    print("B")
elif score >= 60:
    print("C")
else:
    print("F")
