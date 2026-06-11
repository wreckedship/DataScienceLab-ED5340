import matplotlib.pyplot as plt
import numpy as np

x = [1,2,3,4,5,6,7,8]
y = [50,55,65,70,75,78,85,88]

#1
plt.scatter(x,y)

#2
def func(w0,w1,i):
    return w0 + w1*x[i]

def costfunc(w0,w1):
    c = 0
    for i in range (len(x)):
        c += (func(w0,w1,i) - y[i])**2
    c = c/(2*len(x))
    return c

#3
def gradient(x, y, h=1e-6):
    dfdx = (costfunc(x + h, y) - costfunc(x - h, y)) / (2 * h)
    dfdy = (costfunc(x, y + h) - costfunc(x, y - h)) / (2 * h)
    return np.array([dfdx, dfdy])

def stat_point(x0, y0, lr=0.01, max_iter=1000):
    x, y = x0, y0
    for i in range(max_iter):
        grad = gradient(x, y)
        x = x - lr * grad[0]
        y = y - lr * grad[1]
    return x, y

sx, sy = stat_point(x0=0.0, y0=0.0)
print(f"Weights W0 and W1: ({sx},{sy})")


#4
z = []
for i in range(len(x)):
    z.append(func(sx,sy,i))

plt.plot(x,z)
plt.show()

#5
x.append(9)
print(f'Score for 9 hours = {func(sx,sy,8)}')

#6
x.pop()
print(f'MSE = {costfunc(sx,sy)}')


