import numpy as np
import matplotlib.pyplot as plt

IMG_SIZE = 64
def create_blank():
    return np.zeros((IMG_SIZE, IMG_SIZE))

def draw_circle():
    img = create_blank()
    cx, cy = np.random.randint(20, 44, 2)
    r = np.random.randint(8, 15)

    for x in range(IMG_SIZE):
        for y in range(IMG_SIZE):
            if (x - cx)**2 + (y - cy)**2 <= r**2:
                img[x, y] = 1
    return img

def draw_ellipse():
    img = create_blank()
    cx, cy = np.random.randint(20, 44, 2)
    a = np.random.randint(10, 15)
    b = np.random.randint(5, 10)

    for x in range(IMG_SIZE):
        for y in range(IMG_SIZE):
            if ((x - cx)**2)/a**2 + ((y - cy)**2)/b**2 <= 1:
                img[x, y] = 1
    return img

def draw_rectangle(square=False):
    img = create_blank()
    x1, y1 = np.random.randint(10, 30, 2)
    w = np.random.randint(10, 20)
    h = w if square else np.random.randint(5, 20)

    img[x1:x1+w, y1:y1+h] = 1
    return img

def draw_star():
    img = create_blank()
    cx, cy = 32, 32

    for angle in range(0, 360, 72):
        rad = np.deg2rad(angle)
        x = int(cx + 15*np.cos(rad))
        y = int(cy + 15*np.sin(rad))
        img[x-1:x+1, y-1:y+1] = 1

    return img


images = []
labels = []

for _ in range(50):
    images.append(draw_circle());   labels.append(0)
    images.append(draw_ellipse());  labels.append(1)
    images.append(draw_rectangle(False)); labels.append(2)
    images.append(draw_rectangle(True));  labels.append(3)
    images.append(draw_star());     labels.append(4)

features = []

for img in images:
    coords = np.argwhere(img == 1)
    area = len(coords)

    x_min, y_min = coords.min(axis=0)
    x_max, y_max = coords.max(axis=0)

    width = x_max - x_min + 1
    height = y_max - y_min + 1

    perimeter = 0
    for i in range(1, IMG_SIZE-1):
        for j in range(1, IMG_SIZE-1):
            if img[i, j] == 1:
                if np.sum(img[i-1:i+2, j-1:j+2]) < 9:
                    perimeter += 1

    aspect_ratio = max(width, height) / min(width, height)
    extent = area / (width * height)
    area_perimeter_ratio = area / perimeter

    features.append([aspect_ratio, extent, area_perimeter_ratio])

features = np.array(features)

# Normalize
X = (features - np.mean(features)) / np.std(features)
y = np.array(labels)

classes = np.unique(y)

lr = 0.001
lambda_param = 0.01
n_iters = 1000

weights = []
biases = []

for c in classes:
    y_binary = np.where(y == c, 1, -1)

    w = np.zeros(X.shape[1])
    b = 0

    for _ in range(n_iters):
        for i, x_i in enumerate(X):
            condition = y_binary[i] * (np.dot(x_i, w) - b) >= 1

            if condition:
                w -= lr * (2 * lambda_param * w)
            else:
                w -= lr * (2 * lambda_param * w - y_binary[i] * x_i)
                b -= lr * y_binary[i]

    weights.append(w)
    biases.append(b)

weights = np.array(weights)
biases = np.array(biases)


scores = np.dot(X, weights.T) - biases
preds = classes[np.argmax(scores, axis=1)]

accuracy = np.mean(preds == y)
print("Accuracy:", accuracy)


X_plot = X[:, :2]

x_min, x_max = X_plot[:,0].min()-1, X_plot[:,0].max()+1
y_min, y_max = X_plot[:,1].min()-1, X_plot[:,1].max()+1

xx, yy = np.meshgrid(
    np.linspace(x_min, x_max, 100),
    np.linspace(y_min, y_max, 100)
)

grid = np.c_[xx.ravel(), yy.ravel(), np.zeros_like(xx.ravel())]

grid_scores = np.dot(grid, weights.T) - biases
Z = classes[np.argmax(grid_scores, axis=1)]
Z = Z.reshape(xx.shape)

plt.contourf(xx, yy, Z, alpha=0.3)
plt.scatter(X_plot[:,0], X_plot[:,1], c=y, cmap='jet')
plt.xlabel("Aspect Ratio")
plt.ylabel("Extent")
plt.title("Decision Boundary (SVM)")
plt.show()