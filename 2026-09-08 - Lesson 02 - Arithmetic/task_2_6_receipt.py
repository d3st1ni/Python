# Lesson 2 - Task 2.6
# A receipt: price 199.99, quantity 3, discount 15%. Print the subtotal, the discount
# amount and the total, each with exactly 2 decimals and a thousands separator.
# Example: Subtotal:   599.97   Discount:   90.00   Total:   509.97

price = 199.99
quantity = 3
discount_percent = 15

subtotal = price * quantity
discount = subtotal * discount_percent / 100
total = subtotal - discount

print(f"Subtotal: {subtotal:10,.2f}")
print(f"Discount: {discount:10,.2f}")
print(f"Total:    {total:10,.2f}")
