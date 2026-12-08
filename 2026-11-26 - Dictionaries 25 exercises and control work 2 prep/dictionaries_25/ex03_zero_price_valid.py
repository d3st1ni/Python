# Dictionaries - Exercise 03 (class)
# With prices = {"tea": 80, "coffee": 120, "water": 0}, read a product. Print its price or "Not found".
# A zero price is valid.
# Input: water  ->  0

prices = {"tea": 80, "coffee": 120, "water": 0}
product = input()

if product in prices:          # we do not use "if prices.get(...)": 0 is falsy
    print(prices[product])
else:
    print("Not found")
