def checkout(price, tax):
    if price < 0: return 0
    subtotal = price
    total = subtotal * (1 + tax)
    return total
