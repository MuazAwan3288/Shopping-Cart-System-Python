from unicodedata import name

from product import product

class Store:
    def _int_(self):
        self.product = []

        #Grocery
        self.add_product("Milk", "Grocery", 120, 10)
        self.add_product("Rice", "Grocery", 300, 8)
        self.add_product("Bread", "Grocery", 100, 6)
        self.add_product("Eggs", "Grocery", 220, 5)
        self.add_product("Sugar", "Grocery", 180, 7)
        self.add_product("Flour", "Grocery", 250, 6)
        self.add_product("Oil", "Grocery", 550, 4)
        self.add_product("Tea", "Grocery", 400, 5)

        #Clothes
        self.add_product("Shirt", "Clothes", 2000, 4)
        self.add_product("Jeans", "Clothes", 3500, 3)
        self.add_product("Jacket", "Clothes", 6000, 2)
        self.add_product("Trousers", "Clothes", 2800, 3)
        self.add_product("Socks", "Clothes", 300, 10)
        self.add_product("Cap", "Clothes", 500, 6)

        # Electronics
        self.add_product("Laptop", "Electronics", 150000, 2)
        self.add_product("Mobile", "Electronics", 85000, 3)
        self.add_product("Headphones", "Electronics", 3500, 5)
        self.add_product("Keyboard", "Electronics", 2500, 4)
        self.add_product("Mouse", "Electronics", 1500, 6)
        self.add_product("Charger", "Electronics", 2200, 5)

         # Home
        self.add_product("Chair", "Home", 5000, 3)
        self.add_product("Table", "Home", 12000, 2)
        self.add_product("Fan", "Home", 8500, 4)
        self.add_product("Lamp", "Home", 3000, 5)
        self.add_product("Cupboard", "Home", 25000, 1)

        # Stationery
        self.add_product("Notebook", "Stationery", 200, 10)
        self.add_product("Pen", "Stationery", 50, 20)
        self.add_product("Marker", "Stationery", 120, 12)
        self.add_product("Stapler", "Stationery", 600, 4)
        self.add_product("Calculator", "Stationery", 1800, 3)

#===========
#ADD PRODUCT
#===========

    def add_product(self, name, category, price, quantity):
        product = product(name, category, price, quantity)

        self.product.append(product)
        print("Product Added Successfully")

#====================
#DISPLAY ALL PRODUCTS
#====================

    def display_all_product(self):
        if len(self.products) == 0:
            print("Store is Empty")
            return

            print("#####Store Products#####")
            for product in self.products:
                product.display()

#===================
#DISPLAY BY CATEGORY
#===================

    def display_by_category(self, category):
        found = False

        print("\nProduct in ", category)

        for product in self.product:
            if product.category.lower() == category.lower():
                product.display()
                found = True

                if not found:
                    print("Product not found!")

#============
#FIND PRODUCT
#============

    def find_product(self, name):

        for product in self.product:
            if product.name.lower() == name.lower():
                return product
        return None


#==============
#UPDATE PRODUCT
#==============

    def update_product(self, name, price, quantity):
        product = self.find_product(name)

        if product is None:
            print("Product Not Found!")
            return 
        product.price = price
        product.quantity = quantity

        print("Product Updated Successfully")

#==============
#DELETE PRODUCT
#==============

    def delete_product(self, name):
        product = self.find_product(name)

        if product is None:
            print("Product Not Found!")
            return 
        self.product.remove(product)
        print("Product Delete Successfully")

#==============
#SEARCH PRODUCT
#==============
    def search_product(self):
        nmae = input("Enter Name of Product: ")
        product = self.find_product(name)

        if product:
            print("\nProduct Found\n")        
            product.display()

        else:
            print("\nProduct Not Found \n")


    