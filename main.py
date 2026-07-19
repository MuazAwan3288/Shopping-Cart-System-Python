from store import Store
from cart import Cart

store = Store()
cart = Cart()

while True:

    print("\n============================")
    print("      SHOPPING CART SYSTEM    ")
    print("==============================")
    print("1. Admin ")
    print("2. User")
    print("3. Exit")

    choice = input("Enter Choice: ")

#==========    
#ADMIN MENU
#==========

    if choice == '1':
        while True:
            print("\n==== ADMIN MENU ====")
            print("1. Add Product ")
            print("2. Update Product ")
            print("3. View All Product ")
            print("4. Filter By Category ")
            print("5. Search Product ")
            print("6. Delete Product ")
            print("7. Back to Main Menu")

            admin_choice = input("Enter Choice:")

            if admin_choice == "1":
                name = input("Product  Name: ")
                category =input("Product Category: ")
                price = float(input("Product Price:"))
                quantity = int(input("Product Quantiy:"))

                store.add_product(name, category, price, quantity)

            elif admin_choice == "2":
                name = input("Product  Name: ")
                price = float(input("Product New Price:"))
                quantity = int(input("Product New Quantiy:"))

                store.update_product(name, price, quantity)

            elif admin_choice == "3":
                store.display_all_product()

            elif admin_choice == "4":
                category = input("Enter Category: ")
                store.display_by_category(category)

            elif admin_choice == "5":
                store.search_product()

            elif admin_choice == "6":
                name = input("Enter Name of Product ")
                store.delete_product(name)

            elif admin_choice == "7":
                break

            else:
                print("Invalid Choice") 
    elif choice == '2':

        while True:
            print("\n=====USER MENU====")
            print("1. View Store ")
            print("2. Buy Product ")
            print("3. View Cart ")
            print("4. Update Cart ")
            print("5. Delete From Cart ")
            print("6. Total Bill ")
            print("7. Clear Cart ")
            print("8. Back ")

            user_choice = input("Enter Choice: ")

            if user_choice == "1":
                store.display_all_product()

            elif user_choice == "2":
                name = input("Enter name of Product: ")
                product = store.find_product(name)

                if product is None:
                    print("Product Not Found!")

                elif product.quantity == 0:
                    print("Product Out of Stock!")

                else:
                    quantity = int(input("Enter Quantity: "))
                    if quantity > product.quantity:
                        print("Not Enough Stock!")

                    else:
                        product.quantity -= quantity
                        cart.add_to_cart(product, quantity)

            elif user_choice == "3":
                cart.display_cart()

            elif user_choice == "4":
                cart.update_cart()

            elif user_choice == "5":
                cart.delete_cart()

            elif user_choice == "6":
                cart.total_bill()

            elif user_choice == "7":
                cart.clear_cart()

            elif user_choice == "8":
                break

            else:
                print("Invalid Choice!")

    elif choice == "3":           
        print("\n Thanks You For Visiting ")
        break
    else:
        print("Invalid Choice")
        