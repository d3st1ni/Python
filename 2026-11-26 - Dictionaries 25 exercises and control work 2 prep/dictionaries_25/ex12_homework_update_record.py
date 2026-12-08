# Dictionaries - Exercise 12 (homework)
# Read a name and an integer year, then a city, one per line. Create a dictionary with name and year.
# Add 1 to the year, add the city and print the dictionary.
# Input: Leo / 1 / Samara  ->  {'name': 'Leo', 'year': 2, 'city': 'Samara'}

name = input()
year = int(input())
city = input()

record = {'name': name, 'year': year}
record['year'] += 1
record['city'] = city
print(record)
