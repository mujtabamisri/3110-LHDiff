def average(values):
    if not values: return 0
    count = len(values)
    total = sum(values)
    return total / count
