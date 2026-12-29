class Engine:
    def __init__(self,power):
          self.power = power

class Car:
    def __init__(self,name,engine):
         self.name = name
         self.engine = engine

    def display(self):
            print("Car Name:",self.name)
            print("Engine Power:",self.engine.power)

#Creating Engine object
e1 = Engine("120HP")

#Creating Car object
c1 = Car("Swift",e1)

#display details
c1.display()
