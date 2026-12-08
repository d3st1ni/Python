# Lesson 3 - Task 3.7
# Ask for an age and whether the person is a student (yes/no). A discount applies to under-18s,
# over-65s and students. Print "Student: ..." and "Discount: ...".

age = int(input("Age: "))
answer = input("Student? (yes/no): ")

is_student = answer == "yes"       # never bool(answer): "no" would also be True
discount = age < 18 or age > 65 or is_student

print(f"Student: {is_student}")
print(f"Discount: {discount}")
