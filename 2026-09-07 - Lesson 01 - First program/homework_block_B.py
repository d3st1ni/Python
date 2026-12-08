# Lesson 1 - Homework - Block B (intermediate, 3 tasks)

# ---------------------------------------------------------------
# Question 1: Item price + quantity -> "Total: 450.00 RUB".
price = float(input("Item price: "))
quantity = int(input("Quantity: "))
total = price * quantity
print(f"Total: {total} RUB")   # formatting with 2 decimals (:.2f) comes in Lesson 2

# ---------------------------------------------------------------
# Question 2: Room length and width -> floor area + paint cans
# (1 can per 8 m²).
length = float(input("Room length, m: "))
width = float(input("Room width, m: "))
floor_area = length * width
cans = floor_area / 8
print(f"Floor area: {floor_area} m²")
print(f"Paint cans needed: {cans}")

# ---------------------------------------------------------------
# Question 3: Last name, first name, patronymic -> "Hello, [First name] [Patronymic]!"
last = input("Last name: ")
first = input("First name: ")
patronymic = input("Patronymic: ")
print(f"Hello, {first} {patronymic}!")
