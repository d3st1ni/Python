# Lesson 1 - Homework - Block A (basic, 5 tasks)

# ---------------------------------------------------------------
# Question 1: Print your first name, last name and favourite number with an f-string.
first_name = "Albert"
last_name = "Mansurov"
favourite_number = 7
print(f"My name is {first_name} {last_name} and my favourite number is {favourite_number}")

# ---------------------------------------------------------------
# Question 2: Product of 100 and 37, printed with an explanation.
product = 100 * 37
print(f"100 multiplied by 37 is {product}")

# ---------------------------------------------------------------
# Question 3: Area of a circle with radius 7 (π · r², π = 3.14159).
pi = 3.14159
radius = 7
circle_area = pi * radius * radius
print(f"The area of a circle with radius {radius} is {circle_area}")

# ---------------------------------------------------------------
# Question 4: Two numbers via input() -> int -> sum, difference, product.
x = int(input("First whole number: "))
y = int(input("Second whole number: "))
print(f"Sum: {x + y}")
print(f"Difference: {x - y}")
print(f"Product: {x * y}")

# ---------------------------------------------------------------
# Question 5: Swap three variables a, b, c in a cycle (a->b, b->c, c->a).
# That is: the value of a goes to b, the value of b goes to c and the value of c goes to a.
a = 1
b = 2
c = 3
print("Before:", a, b, c)
temp = c      # save c first, it is the one that would be overwritten first
c = b
b = a
a = temp
print("After: ", a, b, c)    # 3 1 2
