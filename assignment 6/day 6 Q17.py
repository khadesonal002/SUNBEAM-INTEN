class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Cart:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def calculate_total(self):
        total = 0
        for item in self.items:
            total += item.price
        return total

# Creating Item objects
i1 = Item("Pen", 10)
i2 = Item("Book", 50)
i3 = Item("Bag", 500)

# Creating Cart object
c1 = Cart()

# Adding items
c1.add_item(i1)
c1.add_item(i2)
c1.add_item(i3)

# Display total price
print("Total Price:", c1.calculate_total())