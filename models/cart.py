from product import Product

class Cart:

    def __init__(self):
        self.cart = []

#===================
#ADD PRODUCT TO CART
#===================

    def add_to_cart(self, product, quantity):

        for item in self.cart:
            if item.name.lower() == product.name.lower():
                item.quantity += quantity
                print("Quantity Update in Cart")
                return

        new_product = Product(product.name, product.category, product.price,quantity)
        self.cart.append(new_product)
        print("Product Added Successfully")


#============
#DISPLAY CART
#============
    
    def display_cart(self):
        if len(self.cart) == 0:
            print("Cart is Empty")
            return

        print("Your Products in Cart")
        total =0

        for item in self.cart:
            item.display()
            total += item.final_price()


        print("---------------------")
        print("Total Bill: ", total)
        print("---------------------")

#====================
#FIND PRODUCT IN CART
#====================

    def find_cart_product(self, name):

        for item in self.cart:
            if item.name.lower() == name.lower():
                return

            name = input("Enter Product Name:")
            product = self.find_cart_product(name)

            if product is None:
                print("Product Not Found in Cart")
                return

            quantity = int(input("Enter new Quantity: "))      
            if quantity <= 0:
                print("Invalid Quantity!")
                return

            product.quantity = quantity
            print("Cart Updated Successfully ")

#========================
#DELETE PRODUCT FROM CART
#========================

    def delete_from_cart(self):
        if len(self.cart) == 0:
            print("Cart is Empty")
            return

        name = input("Enter Name of Product For Deletion: ")
        
        product = self.find_cart_product(name)
        if product is None:
            print("Product Not Found")
            return

        self.cart.remove(product)
        print("Product Removed Successfully")

#====================
#CALCULATE TOTAL BILL
#====================

    def calculate_bill(self):
        total = 0

        for item in self.cart:
            total += item.final_price()

            print("---------------------")
            print("Total Bill: ", total)
            print("---------------------")

#==========
#CLEAR CART
#==========

    def cler_cart(self):
        self.cart.clear()
        print("Cart Cleared Successfully ")

