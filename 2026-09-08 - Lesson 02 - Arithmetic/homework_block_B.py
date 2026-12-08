# Lesson 2 - Homework - Block B (intermediate, 3 tasks)

# ---------------------------------------------------------------
# Question 1: Currency exchange: amount + rate from input -> result as "1,234.56 USD".
amount = float(input("Amount: "))
rate = float(input("Exchange rate: "))
result = amount * rate
print(f"{result:,.2f} USD")

# ---------------------------------------------------------------
# Question 2: Fuel calculator: distance, litres per 100 km and price per litre
# -> cost, rounded to 2 decimals.
distance = float(input("Distance, km: "))
litres_per_100 = float(input("Litres per 100 km: "))
price_per_litre = float(input("Price per litre: "))
litres = distance * litres_per_100 / 100
cost = litres * price_per_litre
print(f"Fuel cost: {round(cost, 2)}")

# ---------------------------------------------------------------
# Question 3: Time converter: total minutes -> "Xh YYmin", with minutes always
# two digits ({m:02}).
total_minutes = int(input("Total minutes: "))
h = total_minutes // 60
m = total_minutes % 60
print(f"{h}h {m:02}min")
