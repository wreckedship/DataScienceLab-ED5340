class Vector:
    def __init__(self,i=0,j=0,k=0):
        self.p = i
        self.q = j
        self.r = k

    def addition(self,other):
        c = Vector()
        c.p = self.p + other.p
        c.q = self.q + other.q
        c.r = self.r + other.r
        c.disp()
    
    def __sub__(self, other):
        c = Vector()
        c.p = self.p - other.p
        c.q = self.q - other.q
        c.r = self.r - other.r
        c.disp()
    
    def __mul__(self, other): #-> Calculates the dot product
        c = Vector()
        c.p = self.p * other.p
        c.q = self.q * other.q
        c.r = self.r * other.r
        return(int(c.p + c.r + c.q))
    
    def cross_pdt(self,other):
        c = Vector()
        c.p = self.q * other.r - self.r * other.q
        c.q = self.r * other.p - self.p * other.r
        c.r = self.p * other.q - self.q * other.p
        c.disp()

    def scalar_mul(self,k):
        c = Vector()
        c.p = k * self.p
        c.q = k * self.q
        c.r = k * self.r
        c.disp()

    def magni(self):
        mag = ((self.p)**2 + (self.q)**2 + (self.r)**2)**(0.5)
        return mag

    def __add__(self, other):
        c = Vector()
        c.p = self.p + other.p
        c.q = self.q + other.q
        c.r = self.r + other.r
        c.disp()
    
    def __eq__(self, other):
        mag1 = self.magni()
        mag2 = other.magni()
        return mag1 == mag2
    
    def __lt__(self, other):
        mag1 = self.magni()
        mag2 = other.magni()
        return mag1 < mag2

    def disp(self):
        print(f"Vector : {self.p}i + {self.q}j + {self.r}k")

a,b,c = input("Enter vector1 : ").split()
p,q,r = input("Enter vector2 : ").split()
a = int(a)
b = int(b)
c = int(c)
p = int(p)
q = int(q)
r = int(r)

A = Vector(a,b,c)
B = Vector(p,q,r)

print("Addition")
A.addition(B)

print("Subtraction")
A - B

print("Dot product")
C = A * B
print(C)

print("Cross product")
A.cross_pdt(B)

k = 5
print("Scalar multiplication with ",k)
A.scalar_mul(k)
B.scalar_mul(k)

magA = A.magni()
magB = B.magni()
print("Magnitude of A : ",magA)
print("Magnitude of B : ",magB)


print("Addition using operator overloading")
A+B


# Comparing magnitudes
if A == B: 
    print("A and B have same magnitude") 
elif A < B: 
    print("Mag. of A is less than B")
else:
    print("Mag. of B is less than A")