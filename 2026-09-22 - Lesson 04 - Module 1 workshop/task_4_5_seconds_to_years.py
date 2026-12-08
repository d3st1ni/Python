# Lesson 4 - Task 4.5 - Big time converter
# Ask for a number of seconds and print it as years, days, hours, minutes and seconds
# (1 year = 365 days). Test with 1_000_000_000.
# Check: 1_000_000_000 s = 31 years 259 days 1 h 46 min 40 s

total = int(input("Seconds: "))

year = 365 * 24 * 3600
day = 24 * 3600

years = total // year
rest = total % year
days = rest // day
rest = rest % day
hours = rest // 3600
rest = rest % 3600
minutes = rest // 60
seconds = rest % 60

print(f"{total:,} s = {years} years {days} days {hours} h {minutes} min {seconds} s")
