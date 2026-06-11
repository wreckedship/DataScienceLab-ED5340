import matplotlib.pyplot as plt
import numpy as np


def derivative(f, x, h=1e-6):
    f_prime = (f(x + h) - f(x)) / h
    return f_prime

def dderivative(f, x, h=1e-6):
    f_prime2 = (f(x+h) - 2*f(x) + f(x-h)) / h**2
    return f_prime2

def f(x):
    return x**3 - 4*x**2 + 6

p = np.arange(-10,10,0.1)

y = f(p)
y_prime = derivative(f, p)
y_prime2 = dderivative(f,p)

plt.figure()
plt.plot(p,y,color = 'r',label = 'y')
plt.plot(p,y_prime,color = 'y',label = 'y\'')
plt.plot(p,y_prime2,color = 'b',label = 'y\'\'')
plt.legend()
plt.show()