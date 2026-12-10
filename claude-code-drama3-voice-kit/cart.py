def total(prices, discount_percent=0):
    """Sum prices and apply a percentage discount."""
    subtotal = sum(prices)
    return round(subtotal - subtotal * discount_percent, 2)
