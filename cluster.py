import numpy as np

n = int(input("Enter number of data points: "))

X = []
for i in range(n):
    point = list(map(float, input(f"Enter point {i+1} (space separated): ").split()))
    X.append(point)

X = np.array(X)

k = int(input("Enter number of clusters (k): "))

centroids = X[:k]

for _ in range(5):
    clusters = []
    for point in X:
        distances = [np.linalg.norm(point - c) for c in centroids]
        clusters.append(int(np.argmin(distances)))

    new_centroids = []
    for i in range(k):
        points = X[np.array(clusters) == i]
        if len(points) > 0:
            new_centroids.append(points.mean(axis=0))
        else:
            new_centroids.append(centroids[i])  # keep old if empty

    centroids = np.array(new_centroids)

print("\nClusters:", clusters)
print("Centroids:\n", centroids)



