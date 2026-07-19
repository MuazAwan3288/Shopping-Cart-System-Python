class Product:

    def __init__(self, name, category, price, quantity):
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity

    def final_price(self):
        return self.price * self.quantity    

    def display(self):
        print(f"{self.name} | {self.category} | Price: {self.price} |Quantity: {self.quantity} | Total: {self.final_price()}")