def average(scores):
    if not scores:
        return None
    return sum(scores) / len(scores)

def add_student(students, sid, name):
    sid = sid.strip()
    name = name.strip()
    if sid == '' or name == '':
        return False
    if sid in students:
        return False
    students[sid] = {'name': name, 'scores': []}
    return True

def add_grade(students, sid, scores):
    if sid not in students:
        return False
    if not 0 <= scores <= 100:
        return False
    students[sid]['scores'].append(scores)
    return True

def report(students):
    if not students:
        print("No students")
        return
    for sid, record in students.items():
        avg = average(record['scores'])
        if avg is None:
            print(sid, record['name'], 'No grades')
        else:
            print(sid, record['name'], f'{avg:.1f}')
            
def main():
    students = {}
    while True:
        command = input('1 add student | 2 add grade | 3 report | 0 exit > ').strip()
        if command == '0':
            break
        elif command == '1':
            sid = input('ID: ')
            name = input('Name: ')
            if add_student(students, sid, name):
                print('Student added')
            else:
                print('Empty field or duplicate ID')
        elif command == '2':
            sid = input('ID: ').strip()
            score = int(input('Score: '))
            if add_grade(students, sid, score):
                print('Grade added')
            else:
                print('Unknown ID or invalid score')
        elif command == '3':
            report(students)
        else:
            print('Unknown command')


main()