# Lesson 10 - Control Work 1 Prep - Part B - Task 1 (2 points): input -> calculation -> formatted output
# Example: currency exchange. Ask for an amount, an exchange rate and a fee in percent.
# Print the money received with 2 decimals and a thousands separator, and how many full thousands it is.
# Example: 2500, 92.4, 1.5 -> Received: 227,535.00 · Full thousands: 227

amount = float(input("Amount: "))
rate = float(input("Rate: "))
fee = float(input("Commission %: "))

received = amount * rate * (1 - fee / 100)

print(f"Received: {received:,.2f}")
print(f"Full thousands: {int(received) // 1000}")
