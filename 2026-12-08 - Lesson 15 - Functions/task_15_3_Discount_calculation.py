def final_price(price, percent = 10):
    return price - price * (percent / 100)

print(final_price(100))
print(final_price(100, 20))