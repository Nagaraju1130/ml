#KNN
import math
n = int(input("Enter number of data points: "))
data = []
labels = []

for i in range(n):
    point = list(map(int, input(f"Enter point {i+1}: ").split()))
    label = input(f"Enter label for point {i+1}: ")
    data.append(point)
    labels.append(label)

test = list(map(int, input("Enter test point: ").split()))

k = int(input("Enter k: "))

def distance(p1, p2):
    return math.sqrt((p1[0]-p2[0])**2 + (p1[1]-p2[1])**2)

distances = []
for i in range(n):
    d = distance(data[i], test)
    distances.append((d, labels[i]))

distances.sort()
neighbors = distances[:k]

count = {}
for _, label in neighbors:
    count[label] = count.get(label, 0) + 1

result = max(count, key=count.get)
print("Predicted class:", result)