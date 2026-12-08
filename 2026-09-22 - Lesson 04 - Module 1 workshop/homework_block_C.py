# Lesson 4 - Homework - Block C (1 mandatory + 1 bonus)

# ---------------------------------------------------------------
# Question 1 (mandatory): "Universal converter": one program that reads a value and prints it in
# at least 8 units from 3 categories (length, data, time), in a neat aligned table.
value = float(input("Value: "))

print("=== Length (value in metres) ===")
print(f"{'km':>10}: {value / 1000:15,.3f}")
print(f"{'miles':>10}: {value / 1609.344:15,.3f}")
print(f"{'feet':>10}: {value * 3.28084:15,.3f}")
print("=== Data (value in bytes) ===")
print(f"{'KB':>10}: {value / 1024:15,.3f}")
print(f"{'MB':>10}: {value / 1024 ** 2:15,.3f}")
print(f"{'GB':>10}: {value / 1024 ** 3:15.3e}")
print("=== Time (value in seconds) ===")
print(f"{'minutes':>10}: {value / 60:15,.3f}")
print(f"{'hours':>10}: {value / 3600:15,.3f}")
print(f"{'days':>10}: {value / 86400:15,.3f}")

# ---------------------------------------------------------------
# Question 2 (bonus): Write 5 of your own "predict the output" questions with answers.
print(9 // 4, 9 % 4)           # 2 1
print(2 ** 3 ** 2)             # 512 (** is evaluated right to left)
print(f"{0.5:.0%}")            # 50%
print(int("12") + 3)           # 15
print(not 0 and "hi")          # hi  (not 0 is True, and returns the second value)
