# Lesson 14 - Task 14.9 (Mini-project) - Gradebook
# 1 / Add student: read a non-empty ID and name. Reject a duplicate ID. Store a record
#     with an empty grade list.
# 2 / Add grade: find the student by ID. Read an integer from 0 to 100; reject an invalid range or an
#     unknown ID.
# 3 / Report: print ID, name and average with one decimal; "No grades" if the list is empty.
#     "No students" if the dictionary is empty.
# 0 / Exit: repeat the menu until 0. Handle unknown commands. Assume the grade is numeric.

students = {}        # created BEFORE the loop

while True:
    command = input('1 add student | 2 add grade | 3 report | 0 exit > ').strip()
    if command == '0':
        break
    elif command == '1':
        sid = input('ID: ').strip()
        name = input('Name: ').strip()
        if sid == '' or name == '':
            print('ID and name must not be empty')
        elif sid in students:
            print('Duplicate ID')
        else:
            students[sid] = {'name': name, 'scores': []}
    elif command == '2':
        sid = input('ID: ').strip()
        if sid not in students:
            print('Unknown ID')
            continue
        score = int(input('Score: '))
        if score < 0 or score > 100:
            print('Invalid score')
        else:
            students[sid]['scores'].append(score)
    elif command == '3':
        if len(students) == 0:
            print('No students')
        for sid, record in students.items():
            scores = record['scores']
            if len(scores) == 0:
                print(sid, record['name'], 'No grades')
            else:
                print(sid, record['name'], f'{sum(scores) / len(scores):.1f}')
    else:
        print('Unknown command')
