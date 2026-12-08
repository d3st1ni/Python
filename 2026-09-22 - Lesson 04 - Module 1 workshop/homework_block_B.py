# Lesson 4 - Homework - Block B (intermediate, 3 tasks)

# ---------------------------------------------------------------
# Question 1: Data plan: monthly GB limit and MB used per day -> days until the limit
# (rounded down) and MB left over (%).
limit_gb = float(input("Monthly limit, GB: "))
mb_per_day = float(input("MB used per day: "))
limit_mb = limit_gb * 1024
days = limit_mb // mb_per_day
left_mb = limit_mb % mb_per_day
print(f"Days until the limit: {days:.0f}")
print(f"MB left over: {left_mb:.2f}")

# ---------------------------------------------------------------
# Question 2: Age in seconds: birth year -> approximate age in seconds, formatted with separators
# and in e-notation.
birth_year = int(input("Birth year: "))
age_years = 2026 - birth_year
age_seconds = age_years * 365 * 24 * 3600
print(f"About {age_seconds:,} seconds")
print(f"About {age_seconds:.3e} seconds")

# ---------------------------------------------------------------
# Question 3: Cooking scaler: grams for 4 servings + desired servings -> scaled grams,
# rounded to 5 g (hint: round(x / 5) * 5).
grams_for_4 = float(input("Grams for 4 servings: "))
servings = int(input("Desired servings: "))
scaled = grams_for_4 / 4 * servings
print(f"Scaled: {round(scaled / 5) * 5} g")
