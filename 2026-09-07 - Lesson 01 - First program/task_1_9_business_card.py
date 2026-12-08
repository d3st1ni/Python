# Lesson 1 - Task 1.9 (Mini-project) - "Business Card"
# Ask the user for a name, a profession and a city, then print a business card
# in exactly this format:
# === Business Card ===
# Name: Anna
# Profession: Programmer
# City: Moscow
# ====================

name = input("Your name: ")
profession = input("Your profession: ")
city = input("Your city: ")

print("=== Business Card ===")
print(f"Name: {name}")
print(f"Profession: {profession}")
print(f"City: {city}")
print("====================")
