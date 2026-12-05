def discount(price, rate):
    savings = round(price * rate, 2)
    return price - savings
