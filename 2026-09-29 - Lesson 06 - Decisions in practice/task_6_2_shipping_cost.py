# Lesson 6 - Task 6.2 - Shipping cost
# Ask for the parcel weight (kg) and the order total. Under 1 kg: 150 · 1-5 kg: 300 ·
# over 5 kg: 300 + 60 for every extra kg above 5. Orders of 3000 or more: free shipping.
# Negative weight: invalid.
# Test: 0.5 kg, 500 -> 150 · 3 kg, 500 -> 300 · 8 kg, 500 -> 480 · 8 kg, 3000 -> 0 · -1 kg -> invalid

weight = float(input("Parcel weight, kg: "))
order = float(input("Order total: "))

if weight < 0:
    print("Invalid weight")
else:
    if order >= 3000:
        cost = 0                       # this rule beats all the others
    elif weight < 1:
        cost = 150
    elif weight <= 5:
        cost = 300
    else:
        cost = 300 + 60 * (weight - 5)
    print(f"Shipping: {cost:.2f}")
