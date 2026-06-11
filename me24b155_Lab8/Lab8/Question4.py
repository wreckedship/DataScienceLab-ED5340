import numpy as np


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


def hessian(x, y, h=1e-6):
    
    d2fdx2  = (f(x+h, y)   - 2*f(x, y) + f(x-h, y))   / h**2
    d2fdy2  = (f(x, y+h)   - 2*f(x, y) + f(x, y-h))   / h**2
    d2fdxdy = (f(x+h, y+h) - f(x+h, y-h)
             - f(x-h, y+h) + f(x-h, y-h)) / (4 * h**2)

    H = np.array([[d2fdx2,  d2fdxdy],
                  [d2fdxdy, d2fdy2 ]])
    return H

def verify_hessian(H):
    det  = H[0,0]*H[1,1] - H[0,1]*H[1,0]   
    tr   = H[0,0] + H[1,1]                 

    if det > 0 and H[0,0] > 0:
        cls = "Local Minimum"
    elif det > 0 and H[0,0] < 0:
        cls = "Local Maximum"
    else:
        cls = "Saddle Point"

    return det, tr, cls

px, py = 1.0, 2.0
grad = gradient(px, py)
print(f"grad f = [{grad[0]},  {grad[1]}]")

sx, sy = stat_point(x0=0.0, y0=0.0)
grad_at_sp = gradient(sx, sy)
print(f"\nStationary Point using gradient descent:")
print(f"x = {sx}")
print(f"y = {sy}")

H = hessian(sx, sy)
det_H, tr_H, cls = verify_hessian(H)

print(f"\nHessian Matrix at ({sx}, {sy}):")
print(H)
print(f"({sx}, {sy}) is {cls}")