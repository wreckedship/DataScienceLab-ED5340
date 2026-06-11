import matplotlib.pyplot as plt
import numpy as np
import csv


x = []
y = []

with open('ice_cream_sales_vs_temperature.csv', mode ='r')as file:
  csvFile = csv.reader(file)
  for lines in csvFile:
        if lines[0] != 'Temperature_C':
            x.append(float(lines[0]))
            y.append(float(lines[1]))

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
def gradient(w0, w1):
    dfdw0 = 0
    dfdw1 = 0
    for i in range(len(x)):
        dfdw0 += (w0 + w1*x[i] - y[i])
        dfdw1 += (w0 + w1*x[i] - y[i])*x[i]

    dfdw0 = dfdw0/len(x)
    dfdw1 = dfdw1/len(x)
    return np.array([dfdw0, dfdw1])

def stat_point(x0, y0, lr=0.0001, max_iter=100000):
    x, y = x0, y0
    for i in range(max_iter):
        grad = gradient(x, y)
        x = x - lr * grad[0]
        y = y - lr * grad[1]
    return x, y

sx, sy = stat_point(x0=0.0, y0=1000.0)
print(f"Weights W0 and W1: ({sx},{sy})")


#4
z = []
for i in range(len(x)):
    z.append(func(sx,sy,i))

plt.plot(x,z)




#Plotting the cost function keeping w0 constant
plt.figure()
w1 = np.arange(-200,200)
c = costfunc(0,w1)
plt.plot(w1,c)
plt.show()


print(f'MSE = {costfunc(sx,sy)}')


