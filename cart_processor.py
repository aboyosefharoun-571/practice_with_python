"""
Small Cort Processor program return recipt of total pay
"""

def process_cart(cart):
    try:
        cart = []
        for item in cart:
            total = item["price"] * item["quentity"]
    except ValueError:
        pass
    