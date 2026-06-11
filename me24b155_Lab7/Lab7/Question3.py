import random
rows1 = int(input("Enter number of rows: "))
cols1 = int(input("Enter number of columns: "))
mat1 = []
for i in range(rows1):
    l=[]
    for j in range(cols1):
        l.append(random.randint(0,9))
    mat1.append(l)
for row in mat1:
    print(row)

mat2 = []
rows2 = int(input("Enter the number of rows: "))
cols2 = int(input("Enter the number of columns: "))
for i in range(rows2):
    l=[]
    for j in range(cols2):
        l.append(random.randint(0,9))
    mat2.append(l)
for row in mat2:
    print(row)

class Matrix:
    def __init__(self, rows, cols, matrix): #Initializing the matrix
        self.__rows = rows
        self.__cols = cols
        self.__matrix = matrix
    def __add__(self, other): #Adding two matrix with operator overloading
        if self.__rows != other.__rows or self.__cols != other.__cols:
            print("Matrices cannot be added")
            return None
        else:
            result = []
            for i in range(self.__rows):
                row = []
                for j in range(self.__cols):
                    row.append(self.__matrix[i][j] + other.__matrix[i][j])
                result.append(row)
            self.printout(result)
        
        
    def __sub__(self, other): #Subtracting two matrix with operator overloading
        if self.__rows != other.__rows or self.__cols != other.__cols:
            print("Matrices cannot be subtracted")
            return None
        else:
            result = []
            for i in range(self.__rows):
                row = []
                for j in range(self.__cols):
                    row.append(self.__matrix[i][j] - other.__matrix[i][j])
                result.append(row)
            self.printout(result)
        
    def __mul__(self, other): #Multiplying two matrix with operator overloading
        if self.__cols != other.__rows:
            print("Matrices cannot be multiplied")
            return None
        else:
            result = []
            for i in range(self.__rows):
                row = []
                for j in range(other.__cols):
                    sum = 0
                    for k in range(self.__cols):
                        sum += self.__matrix[i][k] * other.__matrix[k][j]
                    row.append(sum)
                result.append(row)
            self.printout(result)
    def elementwise_mult(self, other):
        if self.__rows != other.__rows or self.__cols != other.__cols:
            print("Matrices cannot be multiplied element-wise")
            return None
        else:
            result = []
            for i in range(self.__rows):
                row = []
                for j in range(self.__cols):
                    row.append(self.__matrix[i][j] * other.__matrix[i][j]) #Element-wise multiplication
                result.append(row)
            self.printout(result)
        
    def scalar_mult(self,other):
        matrixs = [num for row in self.__matrix for num in row]
        matrixs = list(map(lambda x: x*other, matrixs)) #Scalar multiplication using lambda function and map function
        l = []
        for i in range(self.__rows): 
            l.append(matrixs[i*self.__cols:(i+1)*self.__cols])
        self.printout(l)
    def printout(self,p):
        for row in p:
            print(row)

A = Matrix(rows1, cols1, mat1)
B = Matrix(rows2, cols2, mat2)
print("Addition")
A + B
print("Subtraction")
A - B
print("Multiplication")
A * B
print("Element wise Multiplication")
A.elementwise_mult(B)
print("Scalar Multiplication")
A.scalar_mult(5)
B.scalar_mult(5)