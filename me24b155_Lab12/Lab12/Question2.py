import numpy as np
import matplotlib.pyplot as plt

data = np.array([
    [1, 2],
    [1.5, 1.8],
    [5, 8],
    [8, 8],
    [1, 0.6],
    [9, 11],
    [8, 2],
    [10, 2],
    [9, 3]
])

#K=2
centroids = np.array([
    [1, 2],
    [5, 8]
])

#Iteration 1
distances = np.sqrt(
    (data[:, 0][:, np.newaxis] - centroids[:, 0])**2 +
    (data[:, 1][:, np.newaxis] - centroids[:, 1])**2
)
labels = np.argmin(distances, axis=1)

new_centroids = np.array([
    data[labels == 0].mean(axis=0),
    data[labels == 1].mean(axis=0)
])

print("Iteration 1 centroids:\n", new_centroids)
centroids = new_centroids


#Iteration 2
distances = np.sqrt(
    (data[:, 0][:, np.newaxis] - centroids[:, 0])**2 +
    (data[:, 1][:, np.newaxis] - centroids[:, 1])**2
)
labels = np.argmin(distances, axis=1)

new_centroids = np.array([
    data[labels == 0].mean(axis=0),
    data[labels == 1].mean(axis=0)
])

print("Iteration 2 centroids:\n", new_centroids)
centroids = new_centroids

plt.scatter(data[:, 0], data[:, 1], c=labels)
plt.scatter(centroids[:, 0], centroids[:, 1], marker='x', s=200)
plt.title("K-Means (k=2)")

#K=3
centroids = np.array([
    [1, 2],
    [5, 8],
    [8, 2]
])

#Iter. 1
distances = np.sqrt(
    (data[:, 0][:, np.newaxis] - centroids[:, 0])**2 +
    (data[:, 1][:, np.newaxis] - centroids[:, 1])**2
)
labels = np.argmin(distances, axis=1)

new_centroids = np.array([
    data[labels == 0].mean(axis=0),
    data[labels == 1].mean(axis=0),
    data[labels == 2].mean(axis=0)
])

print("Iteration 1 centroids:\n", new_centroids)
centroids = new_centroids

#Iter. 2
distances = np.sqrt(
    (data[:, 0][:, np.newaxis] - centroids[:, 0])**2 +
    (data[:, 1][:, np.newaxis] - centroids[:, 1])**2
)
labels = np.argmin(distances, axis=1)

new_centroids = np.array([
    data[labels == 0].mean(axis=0),
    data[labels == 1].mean(axis=0),
    data[labels == 2].mean(axis=0)
])

print("Iteration 2 centroids:\n", new_centroids)
centroids = new_centroids

plt.figure()
plt.scatter(data[:, 0], data[:, 1], c=labels)
plt.scatter(centroids[:, 0], centroids[:, 1], marker='x', s=200)
plt.title("K-Means (k=3)")
plt.show()


