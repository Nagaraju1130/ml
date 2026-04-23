import numpy as np

np.random.seed(1)

x = np.array([[0,0],[0,1],[1,0],[1,1]])
y = np.array([[0],[1],[1],[0]])

w1 = np.random.rand(2,2)
w2 = np.random.rand(2,1)

lr = 0.1

def sigmoid(x):
    return 1/(1+np.exp(-x))

for i in range(10000):  
    
    h = sigmoid(np.dot(x, w1))
    o = sigmoid(np.dot(h, w2))

    error = y - o
    
    d_o = error * o * (1 - o)
    d_h = d_o.dot(w2.T) * h * (1 - h)
    
    w2 += lr * h.T.dot(d_o)
    w1 += lr * x.T.dot(d_h)

print("Predicted Output:")
print(o)
print("\nRounded Output:")
print(np.round(o))


