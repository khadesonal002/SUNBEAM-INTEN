class temperature:
    def __init__(self,celcius):
        self.celcius = celcius

    def convert(self):
         return(self.celcius * 9/5) + 32

t1 = temperature(25)
print("Faherenheit:",t1.convert())

      
