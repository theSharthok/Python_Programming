def add_to_cart(product, price, quantity):
    return price * quantity


def calculate_total(cart):
    total = 0
    for item in cart:
        total += item["price"] * item["quantity"]
    return total


def display_cart(cart):
    print("\n--- Shopping Cart ---")
    for item in cart:
        print(item["product"], "-", item["quantity"], "x", item["price"])