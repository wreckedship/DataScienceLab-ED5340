import numpy as np
import matplotlib.pyplot as plt

X = np.array([
    [2.5, 2.4, 1.2, 0.5],
    [0.5, 0.7, 0.3, 0.2],
    [2.2, 2.9, 1.5, 0.7],
    [1.9, 2.2, 1.3, 0.6],
    [3.1, 3.0, 1.8, 0.9],
    [2.3, 2.7, 1.6, 0.8],
    [2.0, 1.6, 1.0, 0.4],
    [1.0, 1.1, 0.6, 0.3],
    [1.5, 1.6, 0.8, 0.4],
    [1.1, 0.9, 0.5, 0.2]
])

# data standardization
X_trans = np.array(list(zip(*X)))
X_mean_trans = []

for i in X_trans:
    s = np.sum(i)
    mean = s/len(i)
    x_mean = i - np.full(len(i),mean)
    X_mean_trans.append(list(x_mean))


X_mean = np.array(list(zip(*X_mean_trans)))

# covariance matrix

Cov = (X_mean_trans @ X_mean)/(len(X))

# eigenvalues and eigenvectors.

eigvalue, eigvector = np.linalg.eig(Cov)

# sorting eigen values

indx = np.argsort(eigvalue)[::-1]

sorted_eigvalue = eigvalue[indx]
sorted_eigvector = eigvector[:, indx]

print("Eigen Values : ",sorted_eigvalue)
print("Eigen Vectors : \n",sorted_eigvector)

# top k principal components

k = 2
prin_comps = sorted_eigvector[:, :k]

# projected data

X_proj = X_mean @ prin_comps

print("Projected data : \n",X_proj)
# visualizing
#Considering only 2 features for a 2d plot 
plt.subplot(1,2,1)
plt.scatter(X[:,0], X[:,1])
plt.title("Original")
plt.xlabel("Feature1")
plt.ylabel("Feature2")

# PCA Transformed
plt.subplot(1,2,2)
plt.scatter(X_proj[:,0], X_proj[:,1])
plt.title("Projected")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")

plt.tight_layout()
plt.show()