
from products import PRODUCTS, display_products
from cart import add_to_cart, view_cart, remove_from_cart, checkout


def main():
    shopping_cart = {}

    print("\n================================")
    print("       WELCOME TO FRESH MART")
    print("      GROCERY SHOPPING APP")
    print("================================")

    while True:
        print("\n----------- MAIN MENU -----------")
        print("1. View Products")
        print("2. Add Product to Cart")
        print("3. View Shopping Cart")
        print("4. Remove Product from Cart")
        print("5. Checkout")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            display_products()

        elif choice == "2":
            display_products()
            add_to_cart(shopping_cart, PRODUCTS)

        elif choice == "3":
            view_cart(shopping_cart, PRODUCTS)

        elif choice == "4":
            remove_from_cart(shopping_cart, PRODUCTS)

        elif choice == "5":
            checkout(shopping_cart, PRODUCTS)

        elif choice == "6":
            print("Thank you for visiting Fresh Mart!")
            break

        else:
            print("Invalid choice! Please select 1-6.")


if __name__ == "__main__":
    main()
