# Lesson 13 - Task 13.5 (CORE) - Compare two clubs
# Python: {"ann","bob","dan"}. Design: {"bob","eve"}. Print: in either, in both, only Python,
# only Design and in exactly one. Use |, &, -, ^ and sort the results for display.

python_club = {'ann', 'bob', 'dan'}
design_club = {'bob', 'eve'}

print("Either:", sorted(python_club | design_club))
print("Both:", sorted(python_club & design_club))
print("Python only:", sorted(python_club - design_club))
print("Design only:", sorted(design_club - python_club))
print("Exactly one:", sorted(python_club ^ design_club))
