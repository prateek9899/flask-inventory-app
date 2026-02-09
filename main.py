from inventory import (
    add_product,
    get_all_products,
    update_product,
    delete_product,
    search_product
)

def show_menu():
    print("\n===== Inventory Management System =====")
    print("1. Add Product")
    print("2. View All Products")
    print("3. Update Product")
    print("4. Delete Product")
    print("5. Search Product")
    print("6. Exit")

while True:
    show_menu()
    choice = input("Enter choice (1-6): ")

    if choice == "1":
        pid = int(input("Product ID: "))
        name = input("Product Name: ")
        qty = int(input("Quantity: "))
        price = int(input("Price: "))

        product = {
            "id": pid,
            "name": name,
            "quantity": qty,
            "price": price
        }

        add_product(product)
        print("Product added successfully")

    elif choice == "2":
        products = get_all_products()
        if not products:
            print("No products found")
        else:
            print("\nID | Name | Quantity | Price")
            print("-" * 35)
            for p in products:
                print(f"{p[0]} | {p[1]} | {p[2]} | {p[3]}")

    elif choice == "3":
        pid = int(input("Enter Product ID to update: "))
        qty = int(input("New Quantity: "))
        price = int(input("New Price: "))
        update_product(pid, qty, price)

    elif choice == "4":
        pid = int(input("Enter Product ID to delete: "))
        delete_product(pid)

    elif choice == "5":
        name = input("Enter product name to search: ")
        results = search_product(name)
        if not results:
            print("No matching products found")
        else:
            for p in results:
                print(f"{p[0]} | {p[1]} | {p[2]} | {p[3]}")

    elif choice == "6":
        print("Exiting application...")
        break

    else:
        print("Invalid choice, try again")
