
def add_to_cart(cart, products):
    try:
        product_id = int(input("Enter product ID: "))
        quantity = int(input("Enter quantity: "))

        if product_id not in products:
            print("Invalid product ID!")
            return

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            return

        available = products[product_id]["stock"]
        already_added = cart.get(product_id, 0)

        if quantity + already_added > available:
            print("Insufficient stock!")
            return

        cart[product_id] = already_added + quantity
        print("Product added successfully!")

    except ValueError:
        print("Please enter valid numbers.")


def view_cart(cart, products):
    if not cart:
        print("Your cart is empty.")
        return

    total = 0
    print("\n========== SHOPPING CART ==========")

    for product_id, quantity in cart.items():
        product = products[product_id]
        subtotal = product["price"] * quantity
        total += subtotal

        print(f"{product['name']} x {quantity} = Rs. {subtotal}")

    print("-----------------------------------")
    print(f"Total Amount: Rs. {total}")


def remove_from_cart(cart, products):
    if not cart:
        print("Your cart is empty.")
        return

    view_cart(cart, products)

    try:
        product_id = int(input("Enter product ID to remove: "))

        if product_id in cart:
            del cart[product_id]
            print("Product removed successfully!")
        else:
            print("Product not found in cart.")

    except ValueError:
        print("Please enter a valid product ID.")


def checkout(cart, products):
    if not cart:
        print("Your cart is empty.")
        return

    total = sum(
        products[product_id]["price"] * quantity
        for product_id, quantity in cart.items()
    )

    print("\n========== FINAL BILL ==========")

    view_cart(cart, products)
    print(f"Grand Total: Rs. {total}")

    for product_id, quantity in cart.items():
        products[product_id]["stock"] -= quantity

    cart.clear()

    print("Order placed successfully!")
    print("Thank you for shopping!")
