import matplotlib.pyplot as plt
import numpy as np


def derivative(f, x, h=1e-6):
    f_prime = (f(x + h) - f(x)) / h
    return f_prime

def dderivative(f, x, h=1e-6):
    f_prime2 = (f(x+h) - 2*f(x) + f(x-h)) / h**2
    return f_prime2

def f(x):
    return x**4 - 4*x**2

p = np.arange(-10,10,0.1)
arr = []

#Checking sign change of f prime and noting them
for i in p:
    if derivative(f,i) * derivative(f,i+0.1) < 0:
        arr.append(((2*i)+0.1)/2)

for j in arr:
    if dderivative(f,j) > 0:
        print(f'x = {j}, f = {f(j)}, f\' = {derivative(f,j)},f\'\' = {dderivative(f,j)} -> Minima')
    elif dderivative(f,j) < 0:
        print(f'x = {j}, f = {f(j)}, f\' = {derivative(f,j)},f\'\' = {dderivative(f,j)} -> Maxima')
    else:
        print(f"Inflection Point Occured at {j}")
    