class Battery:
    def __init__(self,capacity):
        self.capacity = capacity
        
class Mobile:
    def __init__(self,name,battery):
        self.name = name
        self.battery = battery

    def display(self):
        print("Mobile name:",self.name)
        print("Battery Capacity:",self.battery.capacity)
        

#Creating Battery object
b1 = Battery("5000 mAh")

#Creating Mobile object
m1 = Mobile("Iphone",b1)

#Display details
m1.display()
        