
PRODUCTS = {
    1: {"name": "Rice", "price": 60, "stock": 20},
    2: {"name": "Wheat Flour", "price": 45, "stock": 25},
    3: {"name": "Milk", "price": 30, "stock": 15},
    4: {"name": "Sugar", "price": 42, "stock": 20},
    5: {"name": "Cooking Oil", "price": 150, "stock": 10},
    6: {"name": "Apples", "price": 120, "stock": 12},
    7: {"name": "Potatoes", "price": 35, "stock": 30},
    8: {"name": "Tomatoes", "price": 40, "stock": 25}
}


def display_products():
    print("\n========== AVAILABLE PRODUCTS ==========")
    print(f"{'ID':<5}{'Product':<20}{'Price (Rs.)':<15}{'Stock'}")
    print("-" * 55)

    for product_id, details in PRODUCTS.items():
        print(
            f"{product_id:<5}"
            f"{details['name']:<20}"
            f"{details['price']:<15}"
            f"{details['stock']}"
        )
