import numpy as np
import matplotlib.pyplot as plt

x = np.arange(-10.0,10.0,0.1)

#a
y = np.cos(x)
plt.figure()
plt.plot(x,y)
plt.xlabel('x')
plt.ylabel('y')
plt.title("y = cos(x)")

#b
y = np.e**x
plt.figure()
plt.plot(x,y)
plt.xlabel('x')
plt.ylabel('y')
plt.title("y = e^x")

#c
#This automatically consider x greater than 0 condition while plotting
y = np.log(x)
plt.figure()
plt.plot(x,y)
plt.xlabel('x')
plt.ylabel('y')
plt.title("y = log(x)")

plt.show()
