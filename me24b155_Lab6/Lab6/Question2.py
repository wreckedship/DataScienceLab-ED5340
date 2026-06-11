import math

class ComplexNumber:
    def __init__(self, r, i):
        self.real = r
        self.imag = i
    
    def printout(self):
        if self.imag <0:
            print(self.real,self.imag,'j')
        else:
            print(self.real,'+',self.imag,'j')
        
    def __add__(c1,c2):
        c = ComplexNumber(0,0)
        c.real = c1.real + c2.real
        c.imag = c1.imag + c2.imag
        return c

    def __sub__(c1,c2):
        c = ComplexNumber(0,0)
        c.real = c1.real - c2.real
        c.imag = c1.imag - c2.imag
        return c

    def __mul__(c1,c2):
        c = ComplexNumber(0,0)
        c.real = (c1.real * c2.real) - (c1.imag * c2.imag)
        c.imag = (c1.real * c2.imag) + (c1.imag * c2.real)
        return c

class PolarComplex(ComplexNumber):
    def __init__(self,c):
        super().__init__(c.real,c.imag)
        a = math.atan(c.imag / c.real)
        r = ((c.real ** 2) + (c.imag ** 2))**0.5
        self.r = r
        self.a = a

    def printout(self):
        print(self.r,self.a)

    def __mul__(self,other):
        c = [0,0]
        c[0] = self.r * other.r
        c[1] = self.a + other.a
        return c
c1 = ComplexNumber(3, 7)
c2 = ComplexNumber(1, 0)
c3 = c1 + c2
c3.printout()
c4 = c1 - c2
c4.printout()
c5 = c1 * c2
c5.printout()
c6 = PolarComplex(c5)
c6.printout()
c7 = PolarComplex(c4)
c7.printout()
print(c6*c7)
