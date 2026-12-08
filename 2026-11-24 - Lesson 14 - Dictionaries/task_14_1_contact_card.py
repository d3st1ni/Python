# Lesson 14 - Task 14.1 (CORE) - Build a contact card
# Create a dictionary with name, city and year. Print the name and city. Update the city, add a
# course and show the whole dictionary.  Mia, Kazan, 1 -> city = Samara; course = Python

card = {'name': 'Mia', 'city': 'Kazan', 'year': 1}
print(card['name'], card['city'])

card['city'] = 'Samara'       # existing key: the value is replaced
card['course'] = 'Python'     # new key: the pair is added
print(card)
