# Lesson 1 - Homework - Block C (1 mandatory + 1 bonus)

# ---------------------------------------------------------------
# Question 1 (mandatory): "Student Profile": 5 fields via input() + years until age 30.
name = input("Name: ")
age = int(input("Age: "))
city = input("City: ")
university = input("University: ")
hobby = input("Hobby: ")

print("=== Student Profile ===")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"City: {city}")
print(f"University: {university}")
print(f"Hobby: {hobby}")
print(f"Years until 30: {30 - age}")
print("=======================")

# ---------------------------------------------------------------
# Question 2 (bonus): km converter -> metres / miles / feet, rounded to 2 decimals.
km = float(input("Distance in km: "))
metres = km * 1000
miles = km / 1.609344
feet = metres * 3.28084
print(f"{km} km = {round(metres, 2)} m")
print(f"{km} km = {round(miles, 2)} miles")
print(f"{km} km = {round(feet, 2)} feet")
