import matplotlib.pyplot as plt
import numpy as np

y = np.arange(-10,10,0.1)
x = np.arange(-10,10,0.1)

X,Y=np.meshgrid(x,y)

Z = X**2 + Y**2 - 4*X - 6*Y


def f(x, y):
    return x**2 + y**2 - 4*x - 6*y
def gradient(x, y, h=1e-6):

    dfdx = (f(x + h, y) - f(x - h, y)) / (2 * h)
    dfdy = (f(x, y + h) - f(x, y - h)) / (2 * h)
    return np.array([dfdx, dfdy])

def stat_point(x0, y0, lr=0.01, max_iter=1000):
    x, y = x0, y0
    for i in range(max_iter):
        grad = gradient(x, y)
        x = x - lr * grad[0]
        y = y - lr * grad[1]
    return x, y

sx, sy = stat_point(x0=0.0, y0=0.0)
print(f"Optimal Point: ({sx},{sy})")

plt.figure()
plt.contour(x,y,Z)
plt.scatter(sx, sy)
plt.show()
