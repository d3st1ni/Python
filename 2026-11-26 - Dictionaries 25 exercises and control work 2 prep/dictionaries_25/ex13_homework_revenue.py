# Dictionaries - Exercise 13 (homework)
# Read n >= 0 and then n lines "product revenue" (unique names, integer revenue). Print the total
# revenue, then the products with revenue > 100, in input order.
# Input: 3 / tea 120 / coffee 80 / juice 150  ->  350 / tea / juice

n = int(input())
revenue = {}
for i in range(n):
    product, amount = input().split()
    revenue[product] = int(amount)

total = 0
for amount in revenue.values():
    total += amount
print(total)
for product, amount in revenue.items():
    if amount > 100:
        print(product)
