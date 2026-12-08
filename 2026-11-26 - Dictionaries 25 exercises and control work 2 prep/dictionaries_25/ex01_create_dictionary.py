# Dictionaries - Exercise 01 (class)
# Read a name, a city and a year (integer) on three lines. Build a dictionary with the keys
# name, city, year. Print the name and city, then the dictionary.
# Input: Mia / Kazan / 1  ->  Mia Kazan / {'name': 'Mia', 'city': 'Kazan', 'year': 1}

name = input()
city = input()
year = int(input())

person = {'name': name, 'city': city, 'year': year}
print(person['name'], person['city'])
print(person)
