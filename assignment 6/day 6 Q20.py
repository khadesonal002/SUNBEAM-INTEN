class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Order:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def calculate_total(self):
        total = 0
        for product in self.products:
            total += product.price
        return total

# Creating Product objects
p1 = Product("Pen", 10)
p2 = Product("Book", 50)
p3 = Product("Bag", 500)

# Creating Order object
o1 = Order()

# Adding products
o1.add_product(p1)
o1.add_product(p2)
o1.add_product(p3)

# Calculate total amount
print("Total Order Amount:", o1.calculate_total())