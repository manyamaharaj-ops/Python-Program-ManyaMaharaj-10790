


import math
import datetime
import billing_utils

# Store inventory using dictionary
inventory = {
    "P101": {"name": "Laptop", "price": 40000, "stock": 5, "category": "Electronics"},
    "P102": {"name": "Mouse", "price": 500, "stock": 20, "category": "Electronics"},
    "P103": {"name": "Book", "price": 300, "stock": 15, "category": "Education"},
    "P104": {"name": "Bag", "price": 1000, "stock": 10, "category": "Accessories"}
}

cart = []

# Set for unique categories
purchased_categories = set()
promotional_items = {"Electronics", "Accessories"}

while True:
    print("\n===== RETAIL BILLING SYSTEM =====")
    print("1. Show Products")
    print("2. Add to Cart")
    print("3. Generate Invoice")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        for code, item in inventory.items():
            print(code, item["name"],
                  "Price:", item["price"],
                  "Stock:", item["stock"])

    elif choice == "2":
        code = input("Enter Product Code: ")

        if code in inventory:
            try:
                quantity = int(input("Enter Quantity: "))

                if quantity <= 0:
                    print("Invalid quantity!")

                elif quantity > inventory[code]["stock"]:
                    print("Insufficient Stock!")

                else:
                    cart.append((code, quantity))
                    inventory[code]["stock"] -= quantity
                    purchased_categories.add(inventory[code]["category"])
                    print("Product added successfully!")

            except ValueError:
                print("Enter a valid quantity!")

        else:
            print("Product not found!")

    elif choice == "3":
        if not cart:
            print("Cart is empty!")
        else:
            subtotal, discount, gst, total = billing_utils.calculate_bill(
                cart, inventory
            )

            billing_utils.print_invoice(
                cart, inventory, subtotal, discount, gst, total
            )

            print("\nPurchased Categories:", purchased_categories)
            print("Promotional Categories:", promotional_items)

            eligible = purchased_categories & promotional_items
            print("Eligible Categories:", eligible)

            print("Square Root of Total:", math.sqrt(total))
            print("Invoice Time:", datetime.datetime.now())

    elif choice == "4":
        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice!")

