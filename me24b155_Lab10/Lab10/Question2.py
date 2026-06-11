import numpy as np
import matplotlib.pyplot as plt


x1 = [800,1000,1200,1500,1800,2000,2200,2500]
x2 = [2,2,3,3,4,4,5,5]
x3 = [20,15,10,8,5,3,2,1]
y = [40,50,65,75,90,105,120,135]


#Normalizing the inputs so that gradient descent is effective.
x1 = np.array(x1)
x2 = np.array(x2)
x3 = np.array(x3)

x1 = (x1 - np.mean(x1)) / np.std(x1)
x2 = (x2 - np.mean(x2)) / np.std(x2)
x3 = (x3 - np.mean(x3)) / np.std(x3)

#1
def X(i):
    inp = [x1[i],x2[i],x3[i]]
    return inp

#2
def func(w0,w1,w2,w3,i):
    return float(w0 + w1*x1[i] + w2*x2[i] + w3*x3[i])

def costfunc(w0,w1,w2,w3):
    c = 0
    for i in range (len(x1)):
        c += (func(w0,w1,w2,w3,i) - y[i])**2
    c = c/(2*len(x1))
    return c

#3
def gradient(w0,w1,w2,w3):
    dfdw0 = 0
    dfdw1 = 0
    dfdw2 = 0
    dfdw3 = 0

    for i in range(len(x1)):
        dfdw0 += (w0 + w1*x1[i] + w2*x2[i] + w3*x3[i] - y[i])
        dfdw1 += (w0 + w1*x1[i] + w2*x2[i] + w3*x3[i] - y[i])*x1[i]
        dfdw2 += (w0 + w1*x1[i] + w2*x2[i] + w3*x3[i] - y[i])*x2[i]
        dfdw3 += (w0 + w1*x1[i] + w2*x2[i] + w3*x3[i] - y[i])*x3[i]
    dfdw0 = dfdw0/len(x1)
    dfdw1 = dfdw1/len(x1)
    dfdw2 = dfdw2/len(x1)
    dfdw3 = dfdw3/len(x1)
    return np.array([dfdw0,dfdw1,dfdw2,dfdw3])

def stat_point(w00, w10,w20, w30, lr=0.01, max_iter=10000):
    w0,w1,w2,w3 = w00, w10,w20, w30
    for i in range(max_iter):
        grad = gradient(w0,w1,w2,w3)
        w0 = w0 - lr * grad[0]
        w1 = w1 - lr * grad[1]
        w2 = w2 - lr * grad[2]
        w3 = w3 - lr * grad[3]
    return w0,w1,w2,w3

w0,w1,w2,w3 = stat_point(0,0,0,0)
print(f"Weights : ({w0},{w1},{w2},{w3})")


#4
z = []
for i in range (len(x1)):
    z.append(func(w0,w1,w2,w3,i))

print('Price:', z)

print(f'MSE = {costfunc(w0,w1,w2,w3)}')