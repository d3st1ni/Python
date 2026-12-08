# Lesson 2 - Homework - Block C (1 mandatory + 1 bonus)

import math

# ---------------------------------------------------------------
# Question 1 (mandatory): "Loan estimator": amount, yearly rate, months -> total paid and
# monthly payment (simple interest), formatted as money.
loan = float(input("Loan amount: "))
yearly_rate = float(input("Yearly rate (%): "))
months = int(input("Months: "))

interest = loan * yearly_rate / 100 * months / 12     # simple interest
total_paid = loan + interest
monthly = total_paid / months
print(f"Total paid:      {total_paid:12,.2f}")
print(f"Monthly payment: {monthly:12,.2f}")

# ---------------------------------------------------------------
# Question 2 (bonus): BMI calculator (kg, cm) -> BMI with 1 decimal and the value rounded
# with round(), floor and ceil.
kg = float(input("Weight, kg: "))
cm = float(input("Height, cm: "))
m = cm / 100
bmi = kg / m ** 2
print(f"BMI: {bmi:.1f}")
print(f"round: {round(bmi)}  floor: {math.floor(bmi)}  ceil: {math.ceil(bmi)}")
