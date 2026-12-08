# Lesson 3 - Task 3.5
# Print 0.1 + 0.2 == 0.3, then round(0.1 + 0.2, 2) == 0.3, then
# abs((0.1 + 0.2) - 0.3) < 0.0001. Explain the three answers in a comment.

print(0.1 + 0.2 == 0.3)                    # False
print(round(0.1 + 0.2, 2) == 0.3)          # True
print(abs((0.1 + 0.2) - 0.3) < 0.0001)     # True

# 1) False: 0.1 + 0.2 gives 0.30000000000000004 because decimals are stored in binary
#    and are not exact.
# 2) True: rounding to 2 decimals removes the tiny error and leaves 0.3.
# 3) True: we check that the difference is very small (a tolerance). This is how
#    programmers really compare floats.
