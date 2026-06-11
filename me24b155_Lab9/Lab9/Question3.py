import numpy as np
import matplotlib.pyplot as plt

def func(w1,w2):
    return((w1-8)**2 + (w2-8)**2)

w1 = np.arange(-20.0, 20.0, 0.1)
w2 = np.arange(-20.0, 20.0, 0.1)
W1,W2=np.meshgrid(w1,w2)
Z = (W1-8)**2 + (W2-8)**2
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(W1, W2, Z)

fig = plt.figure()
plt.contour(w1, w2, Z)
alph = np.arange(-10,10,0.1)
plt.plot(alph,2*alph)
optalpha = 4.8
plt.scatter(optalpha,2*optalpha)

plt.show()

