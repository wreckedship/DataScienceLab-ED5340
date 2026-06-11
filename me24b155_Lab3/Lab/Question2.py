import math

x = input("Input the value of x: ")
num = input("Input number of terms to be computed: ")

x = int(x)
num = int(num)

#Exp
exp = 0
for i in range(num):
    exp += (x**i)/math.factorial(i)

print("exp(x) =",exp)

# sin x
sin = 0
for i in range(num):
    sin += ((-1)**i) * (x**(2*i+1))/math.factorial(2*i+1)

print("sin(x) =",sin)

#cos x
cos = 0
for i in range(num):
    cos += ((-1)**i)*(x**(2*i)) / math.factorial(2*i)

print("cos(x) =",cos)