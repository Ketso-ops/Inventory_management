from inventory import create_table, add_product, update_product, delete_product, list_products



def menu():

    print("\n=== Inventory Management ===")

    print("1. Add Product")

    print("2. Update Product")

    print("3. Delete Product")

    print("4. List Products")

    print("5. Exit")

    choice = input("Choose an option: ")

    return choice



def main():

    create_table()

    while True:

        choice = menu()

        if choice == "1":

            name = input("Product Name: ")

            quantity = int(input("Quantity: "))

            price = float(input("Price: "))

            add_product(name, quantity, price)

            print("Product added successfully.")

        elif choice == "2":

            product_id = int(input("Product ID to update: "))

            name = input("New name (press enter to skip): ")

            quantity = input("New quantity (press enter to skip): ")

            price = input("New price (press enter to skip): ")

            update_product(

                product_id,

                name=name if name else None,

                quantity=int(quantity) if quantity else None,

                price=float(price) if price else None

            )

            print("Product updated successfully.")

        elif choice == "3":

            product_id = int(input("Product ID to delete: "))

            delete_product(product_id)

            print("Product deleted successfully.")

        elif choice == "4":

            products = list_products()

            print("\nID | Name | Quantity | Price")

            print("----------------------------")

            for p in products:

                print(f"{p[0]} | {p[1]} | {p[2]} | {p[3]}")

        elif choice == "5":

            print("Exiting...")

            break

        else:

            print("Invalid option. Try again.")



if __name__ == "__main__":

    main()