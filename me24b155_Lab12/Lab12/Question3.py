import numpy as np
from sklearn.neighbors import NearestNeighbors
import matplotlib.pyplot as plt


def load_xyz(file_path):
    datapoints = []
    gt_normals = []
    with open(file_path, 'r') as f:
        for l in f:
            p = l.strip().split()
            if len(p) >= 3:
                datapoints.append([float(p[0]), float(p[1]), float(p[2])])
                gt_normals.append([float(p[3]), float(p[4]), float(p[5])])
    return np.array(datapoints), np.array(gt_normals)


def estimate_normals(points, k=10):
    nbrs = NearestNeighbors(n_neighbors=k).fit(points)
    value, indices = nbrs.kneighbors(points)

    normals = np.zeros_like(points)

    for i in range(points.shape[0]):
        neighbors = points[indices[i]]

        mean = np.mean(neighbors, axis=0)
        centered = neighbors - mean

        cov = np.dot(centered.T, centered) / k

        eigenvalues, eigenvectors = np.linalg.eigh(cov)

        normal = eigenvectors[:, 0]
        normal /= np.linalg.norm(normal)

        normals[i] = normal

    return normals


def compute_angular_error(n1, n2):
    dot = np.sum(n1 * n2, axis=1)
    dot = np.clip(dot, -1.0, 1.0)
    return np.degrees(np.arccos(dot))


def visualize(points, normals, step=200, title="Normals"):
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    ax.scatter(points[:, 0], points[:, 1], points[:, 2], s=1)

    for i in range(0, len(points), step):
        p = points[i]
        n = normals[i]
        ax.quiver(p[0], p[1], p[2],
                  n[0], n[1], n[2],
                  length=2.0)

    ax.set_title(title)
    plt.show()


def run(points,gt_normals):
    k_values = [5, 10, 20]

    for k in k_values:
        print(f"\n=== k = {k} ===")

        normals = estimate_normals(points, k=k)

        dot = np.sum(normals * gt_normals, axis=1)
        normals[dot < 0] *= -1

        error = compute_angular_error(normals, gt_normals)

        print(f"Mean Error: {np.mean(error):.4f}°")

        visualize(points, normals, title=f"Normals (k={k})")


file_path = "armadillo.xyz"
points,gt_normals = load_xyz(file_path)
print("Loaded points:", points.shape)
run(points, gt_normals)