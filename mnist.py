import numpy as np
from tensorflow.keras.datasets import mnist

(x_train, y_train), (x_test, y_test) = mnist.load_data()

x_train = x_train.reshape(60000, 784) / 255
x_test = x_test.reshape(10000, 784) / 255

np.random.seed(42)
W = np.random.randn(784, 10) * 0.01
b = np.zeros((1, 10))

lr = 0.1

for i in range(1000):
    idx = np.random.randint(0, 60000)
    x = x_train[idx:idx+1]
    y = y_train[idx]

    z = np.dot(x, W) + b
    exp = np.exp(z)
    pred = exp / np.sum(exp)

    y_one = np.zeros((1, 10))
    y_one[0, y] = 1

    error = pred - y_one

    W -= lr * np.dot(x.T, error)
    b -= lr * error

correct = 0

for i in range(1000):
    z = np.dot(x_test[i:i+1], W) + b
    pred = np.argmax(z)
    if pred == y_test[i]:
        correct += 1

print("Accuracy:", correct / 1000)