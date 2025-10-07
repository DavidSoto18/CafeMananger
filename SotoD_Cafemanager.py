

def main():
    cafe_name = "Soto Cafe"
    tax_rate = 0.07

    cart_items = []
    discount_applied = False

    print("=" * 50)
    print("   Welcome to", cafe_name)
    print("=" * 50)

    while True:
        print("\nMenu:")
        print("1 - Add item")
        print("2 - View cart")
        print("3 - Remove item")
        print("4 - Checkout")
        print("5 - Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            name = input("Item name: ")
            try:
                price = float(input("Price: "))
                qty = int(input("Quantity: "))
            except:
                print("Please enter valid numbers.")
                continue

            cart_items.append({
                "name": name,
                "price": price,
                "qty": qty
            })
            print(f"{qty} x {name} added to cart.")

        elif choice == '2':
            if not cart_items:
                print("Cart is empty.")
                continue

            print("\nYour Cart:")
            subtotal = 0
            for idx, item in enumerate(cart_items):
                total = item['price'] * item['qty']
                subtotal += total
                print(f"{idx+1}) {item['qty']} x {item['name']} @ ${item['price']:.2f} = ${total:.2f}")

            print(f"Subtotal: ${subtotal:.2f}")

        elif choice == '3':
            if not cart_items:
                print("Nothing to remove.")
                continue

            try:
                num = int(input("Item number to remove: "))
                if 1 <= num <= len(cart_items):
                    removed = cart_items.pop(num - 1)
                    print(f"Removed {removed['name']}")
                else:
                    print("Invalid item number.")
            except:
                print("Enter a valid number.")

        elif choice == '4':
            if not cart_items:
                print("Nothing to checkout.")
                continue

            subtotal = sum(item['price'] * item['qty'] for item in cart_items)

            code = input("Discount code (if any): ").strip()
            discount = 0

            if code.upper() == "STUDENT10":
                if not discount_applied:
                    discount = subtotal * 0.10
                    discount_applied = True
                    print("Student discount applied.")
                else:
                    print("Discount already used.")
            elif code:
                print("Invalid code.")

            tax = (subtotal - discount) * tax_rate
            total = subtotal - discount + tax

            print("\n----- Receipt -----")
            print(f"Subtotal: ${subtotal:.2f}")
            print(f"Discount: -${discount:.2f}")
            print(f"Tax: ${tax:.2f}")
            print(f"Total: ${total:.2f}")
            print("-------------------")
            print(f"Thanks for coming to {cafe_name}!")

            cart_items.clear()

        elif choice == '5':
            print("Goodbye!")
            break

        else:
            print("Not a valid option.")

if __name__ == "__main__":
    main()
