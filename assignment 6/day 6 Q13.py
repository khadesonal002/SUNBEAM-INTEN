class Address:
    def __init__(self,city,state):
        self.city = city
        self.state = state

class Person:
    def __init__(self,name,address):
        self.name = name
        self.address = address

    def display(self):
        print("Person name:",self.name)
        print("City:",self.address.city)
        print("State:",self.address.state)

#Creating Adress object
a1 = Address("Satara","Maharashtra")

#Creating Person object
p1 = Person("Sonal",a1)

#Display details
p1.display()
        