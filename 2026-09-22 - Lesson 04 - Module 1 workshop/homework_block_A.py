# Lesson 4 - Homework - Block A (basic, 5 tasks)

# ---------------------------------------------------------------
# Question 1: Length converter: metres -> km, miles (1 mi = 1609.344 m) and feet, 3 decimals.
metres = float(input("Metres: "))
print(f"km:    {metres / 1000:.3f}")
print(f"miles: {metres / 1609.344:.3f}")
print(f"feet:  {metres * 3.28084:.3f}")

# ---------------------------------------------------------------
# Question 2: Minutes -> hours and minutes, e.g. 135 -> 2 h 15 min.
minutes = int(input("Minutes: "))
print(f"{minutes} -> {minutes // 60} h {minutes % 60} min")

# ---------------------------------------------------------------
# Question 3: Weight: kg -> pounds and ounces (1 kg = 2.20462 lb, 1 lb = 16 oz).
kg = float(input("kg: "))
pounds = kg * 2.20462
print(f"{kg} kg = {pounds:.2f} lb = {pounds * 16:.2f} oz")

# ---------------------------------------------------------------
# Question 4: Print 2 ** 64 with a thousands separator and in scientific notation.
big = 2 ** 64
print(f"{big:,}")
print(f"{big:e}")

# ---------------------------------------------------------------
# Question 5: Redo any quiz question you got wrong and explain the answer in a comment.
print(-7 // 2)        # -4: // rounds DOWN (towards minus infinity), not towards zero
print(round(2.5))     # 2: halves are rounded to the nearest EVEN number (banker's rounding)
print(bool("0"))      # True: "0" is non-empty text, and all non-empty text is True
