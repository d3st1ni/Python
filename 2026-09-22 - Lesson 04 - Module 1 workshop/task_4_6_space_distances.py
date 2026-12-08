# Lesson 4 - Task 4.6 - Space distances
# Ask for a distance in km and print it in light-seconds, astronomical units (AU) and light-years.
# Use scientific notation where numbers get tiny or huge.
# c = 299_792.458 km/s · 1 AU = 149_597_870.7 km · 1 light-year = 9.461e12 km
# Try Mars at closest approach: 54_600_000 km. How many minutes does a radio message take?

LIGHT_SPEED = 299_792.458       # km/s
AU = 149_597_870.7              # km
LIGHT_YEAR = 9.461e12           # km

km = float(input("Distance in km: "))

light_seconds = km / LIGHT_SPEED
print(f"Light-seconds: {light_seconds:,.2f}")
print(f"Radio message: {light_seconds / 60:,.2f} minutes")
print(f"AU:            {km / AU:,.3f}")
print(f"Light-years:   {km / LIGHT_YEAR:.3e}")
