# Lesson 14 - Task 14.8 (STRETCH+) - Course averages
# With the student records, print each name and their average with one decimal. For an empty list
# print "No grades". Then print the overall average of all grades, if there are any.
# Mia [80, 100], Leo [], Zoe [70] -> 90.0, No grades, 70.0; overall 83.3

students = {'Mia': [80, 100], 'Leo': [], 'Zoe': [70]}

all_total = 0
all_count = 0
for name, scores in students.items():
    if len(scores) == 0:
        print(name, 'No grades')
    else:
        total = 0
        for s in scores:
            total += s
        print(name, f'{total / len(scores):.1f}')
        all_total += total
        all_count += len(scores)

if all_count > 0:
    print(f'Overall: {all_total / all_count:.1f}')
else:
    print('Overall: No grades')
