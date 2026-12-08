# Lesson 1 - Task 1.8
# A temperature converter from Celsius to Fahrenheit.
# Formula: F = C × 9/5 + 32
# Example: Temperature in °C: 25  ->  25.0°C = 77.0°F

celsius = float(input("Temperature in °C: "))
fahrenheit = celsius * 9 / 5 + 32

print(f"{celsius}°C = {fahrenheit}°F")
