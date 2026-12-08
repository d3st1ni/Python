# Dictionaries - Exercise 04 (class)
# With stock = {"pen": 5, "book": 3}, read a new product and its quantity, then the new quantity of pen.
# Add the product, update pen and remove book with pop(). Print the removed quantity and the dictionary.
# Input: bag 4 / 8  ->  3 / {'pen': 8, 'bag': 4}

stock = {"pen": 5, "book": 3}
product, quantity = input().split()
pen = int(input())

stock[product] = int(quantity)
stock["pen"] = pen
removed = stock.pop("book")

print(removed)
print(stock)
