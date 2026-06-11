#a
class student:
    def __init__(self,n,r):
        self.name = n
        self.roll = r

    def printout(self):
        print("Name:",self.name,"\nRoll No.",self.roll)

#b
s1 = student("Sarfraz",10)
print(s1.name)
print(s1.roll)
print('-----------------------')

#c
s1.printout()
print('-----------------------')

#d
s2 = student("Ramu",11)
s2.printout()
print('-----------------------')

#e
print(type(s1))



