# Dictionaries - Exercise 22 (advanced)
# Read n >= 0 and then n lines "product price quantity" (non-negative integers). Accumulate the sales
# value per product. Print each product and its total in order of appearance, then the grand total.
# Input: 4 / tea 10 2 / book 50 1 / tea 12 3 / book 40 2  ->  tea 56 / book 130 / Total: 186

n = int(input())
sales = {}
for i in range(n):
    product, price, quantity = input().split()
    sales[product] = sales.get(product, 0) + int(price) * int(quantity)

grand_total = 0
for product, total in sales.items():
    print(product, total)
    grand_total += total
print("Total:", grand_total)
