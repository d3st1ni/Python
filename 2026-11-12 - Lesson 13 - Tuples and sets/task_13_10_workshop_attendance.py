# Lesson 13 - Task 13.10 (Mini-project) - Workshop attendance
# Each tuple is (topic, person). Topics are Python or Data. Normalise both fields with
# strip().lower(). Build a set of attendees per topic. Report: attendees, both topics,
# exactly one, registered but absent, unexpected visitors and number of unique visitors.

registered = {'ann', 'bob', 'cy', 'dan'}
logs = [
    (' Python ', 'Ann'), ('python', 'BOB'),
    ('Data', 'bob'), ('data', 'Cy'),
    ('python', 'ann'), ('data', 'Eve')
]

python_people = set()
data_people = set()
for topic, person in logs:
    topic = topic.strip().lower()
    person = person.strip().lower()
    if topic == 'python':
        python_people.add(person)
    else:
        data_people.add(person)

attended = python_people | data_people
print('Attended:', sorted(attended))
print('Both:', sorted(python_people & data_people))
print('Exactly one:', sorted(python_people ^ data_people))
print('Absent:', sorted(registered - attended))
print('Unexpected:', sorted(attended - registered))
print('Unique visitors:', len(attended))
