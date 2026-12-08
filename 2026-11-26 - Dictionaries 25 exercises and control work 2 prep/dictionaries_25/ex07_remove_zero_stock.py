# Dictionaries - Exercise 07 (class)
# Read n >= 0 and then n lines "product quantity" (unique names, quantities >= 0). Remove from the dictionary
# the products with zero stock and print it. Use a copy (snapshot) of the keys.
# Input: 4 / pen 5 / book 0 / bag 3 / ruler 0  ->  {'pen': 5, 'bag': 3}

n = int(input())
stock = {}
for i in range(n):
    product, quantity = input().split()
    stock[product] = int(quantity)

for product in list(stock.keys()):      # snapshot: never delete while looping over the dict directly
    if stock[product] == 0:
        del stock[product]
print(stock)
