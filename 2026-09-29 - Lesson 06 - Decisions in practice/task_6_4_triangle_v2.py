# Lesson 6 - Task 6.4 - Triangle v2
# Validate three sides as on the slide, then print the type by sides AND by angles:
# right if the squares of the two short sides add up to the square of the longest;
# otherwise acute or obtuse. Compare with a tolerance: abs(a² + b² - c²) < 0.001.

a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))

ok = a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a

if not ok:
    print("Not a triangle")

if ok:
    # by sides
    if a == b == c:
        print("Equilateral")
    elif a == b or b == c or a == c:
        print("Isosceles")
    else:
        print("Scalene")

    # find the longest side (as in Task 5.2) and the two short ones
    longest = a
    short1 = b
    short2 = c
    if b > longest:
        longest = b
        short1 = a
        short2 = c
    if c > longest:
        longest = c
        short1 = a
        short2 = b

    # by angles
    difference = short1 ** 2 + short2 ** 2 - longest ** 2
    if abs(difference) < 0.001:
        print("Right-angled")
    elif difference > 0:
        print("Acute")
    else:
        print("Obtuse")
