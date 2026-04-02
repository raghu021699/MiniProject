# Shopping Cart

cart = []   # List to store cart items


# 1. Add Product
def add_product():
    name = input("Enter product name: ")
    price = float(input("Enter price: "))
    qty = int(input("Enter quantity: "))

    item = {
        "name": name,
        "price": price,
        "quantity": qty
    }

    cart.append(item)
    print("Product added to cart!")


# 2. Calculate Total Bill
def calculate_bill():
    total = 0
    for item in cart:
        total += item["price"] * item["quantity"]
    print(f" Total Bill Amount: ${total:.2f}\n")


# 3. Remove Item
def remove_item():
    name = input("Enter product name to remove: ")

    for item in cart:
        if item["name"] == name:
            cart.remove(item)
            print("Item removed!")
            return

    print("Item not found!")


# 4. Display Cart (Formatted)
def display_cart():
    if not cart:
        print("Cart is empty!")
        return

    print("\n" + "="*45)
    print(f"{'SHOPPING CART':^45}")
    print("="*45)

    print(f"{'Product':<15} {'Price':<10} {'Qty':<5} {'Total':<10}")
    print("-"*45)

    for item in cart:
        total = item["price"] * item["quantity"]
        print(f"{item['name']:<15} ${item['price']:<9.2f} {item['quantity']:<5} ${total:<10.2f}")

    print("="*45 + "\n")


# Main Menu Loop
while True:
    print("========= SHOPPING CART MENU =========")
    print("1. Add Product")
    print("2. Remove Product")
    print("3. Display Cart")
    print("4. Calculate Bill")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_product()
    elif choice == "2":
        remove_item()
    elif choice == "3":
        display_cart()
    elif choice == "4":
        calculate_bill()
    elif choice == "5":
        print("Thank you for shopping. Have a nice day!")
        break
    else:
        print("Invalid choice, try again!\n")
