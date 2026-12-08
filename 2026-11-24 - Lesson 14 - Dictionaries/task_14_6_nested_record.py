# Lesson 14 - Task 14.6 (CORE) - Read a nested record
# With two student records, print Mia's second grade. Add 95 to Leo's grades.
# Print Leo's updated record.  Mia: [84, 91]; Leo: [70, 80] -> Leo: [70, 80, 95]

students = {
    'Mia': {'scores': [84, 91]},
    'Leo': {'scores': [70, 80]},
}

print(students['Mia']['scores'][1])         # key -> key -> index
students['Leo']['scores'].append(95)
print('Leo:', students['Leo'])
