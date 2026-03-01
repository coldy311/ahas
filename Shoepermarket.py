def display_menu():
    print("\n---------------------------------")
    print("     WELCOME TO OUR SHOEPERMARKET     ")
    print("---------------------------------")
    print("1. Nike           - ₱5500")
    print("2. Adidas         - ₱3300")
    print("3. New Balance    - ₱3000")
    print("4. Puma           - ₱2800")
    print("5. Sneakers       - ₱3000")
    print("6. Converse       - ₱3500")
    print("7. Under Armour   - ₱3100")
    print("8. View Cart")
    print("9. Checkout")
    print("0. Exit")
    print("\n")

# LIST OF SHOES
shoes = {
    1: ("Nike", 5500),
    2: ("Adidas", 3300),
    3: ("New Balance", 3000),
    4: ("Puma", 2800),
    5: ("Sneakers", 3000),
    6: ("Converse", 3500),
    7: ("Under Armour", 3100)
}

cart = []
total = 0


while True:
    display_menu()

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input! Please enter a number.")
        continue

    # ADDING TO CART
    if choice in shoes:
        name, price = shoes[choice]

        try:
            quantity = int(input(f"Enter quantity for {name}: "))
            if quantity <= 0:
                print("Quantity must be greater than 0.")
                continue
        except ValueError:
            print("Invalid quantity!")
            continue

        subtotal = price * quantity
        total += subtotal
        cart.append((name, quantity, subtotal))

        print(f"{name} added to cart!")
        print(f"Subtotal: ₱{subtotal}")

    #  VIEW CART
    elif choice == 8:
        while True:
            print("\n=========== YOUR CART ===========")

            if not cart:
                print("Your cart is empty.")
            else:
                for index, item in enumerate(cart, start=1):
                    print(f"{index}. {item[0]}  x{item[1]}  - ₱{item[2]}")

                print("---------------------------------")
                print(f"TOTAL: ₱{total}")

            print("\n0. Back to Main Menu")

            try:
                back = int(input("Choose: "))
                if back == 0:
                    break
                else:
                    print("Invalid choice. Press 0 to go back.")
            except ValueError:
                print("Invalid input!")

   #CHECKOUT
    elif choice == 9:
        if not cart:
            print("Your cart is empty.")
        else:
            print("\n=========== CHECKOUT ===========")
            for index, item in enumerate(cart, start=1):
                print(f"{index}. {item[0]} x{item[1]} - ₱{item[2]}")
            print("---------------------------------")
            print(f"Total Amount: ₱{total}")
            print("Thank you for shopping!")
            break
   #EXITTT
    elif choice == 0:
        print("Thank you! Sa uulitin.")
        break

    else:
        print("Invalid choice. Please select from the menu.")