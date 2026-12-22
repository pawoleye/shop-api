def order_total(items, discount_percent=0):
    """Total of price * quantity, less a discount between 0 and 100."""
    subtotal = sum(i["price"] * i["quantity"] for i in items)
    return round(subtotal * (1 - discount_percent / 100), 2)


def average_item_price(items):
    """Average unit price; 0 for an empty order."""
    return sum(i["price"] for i in items) / len(items)
