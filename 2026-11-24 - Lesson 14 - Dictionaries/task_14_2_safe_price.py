# Lesson 14 - Task 14.2 (CORE) - Safe price lookup
# With the prices of three products, read a product name. Print its price or "Not found".
# Try a key that exists and an unknown one.  tea -> 80; milk -> Not found

prices = {'tea': 80, 'coffee': 120, 'juice': 100}
name = input('Product: ').strip().lower()

if name in prices:
    print(prices[name])
else:
    print('Not found')
