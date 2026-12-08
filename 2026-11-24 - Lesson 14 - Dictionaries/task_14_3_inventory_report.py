# Lesson 14 - Task 14.3 (STRETCH) - Inventory report
# For the stock dictionary, print each product and quantity. Print the total quantity and the names
# of products with zero stock. Use items().
# pen: 5, book: 0, bag: 3; total = 8; empty = book

stock = {'pen': 5, 'book': 0, 'bag': 3}

total = 0
empty = []
for product, quantity in stock.items():
    print(f'{product}: {quantity}')
    total += quantity
    if quantity == 0:
        empty.append(product)

print('Total:', total)
print('Empty:', ', '.join(empty))
