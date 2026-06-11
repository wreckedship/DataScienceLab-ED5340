class Car:
    def __init__(self,make,model,year):
        self.make = make
        self.model = model
        self.year = year

    def printout(self):
        print("Make:",self.make)
        print("Model:",self.model)
        print("Year of Manufacture:",self.year)

make = input("Enter the Car make to be added: ")
model = input("Enter the Car model to be added: ")
year = input("Enter the Car manufacture year to be added: ")

c1 = Car(make,model,int(year))
c1.printout()