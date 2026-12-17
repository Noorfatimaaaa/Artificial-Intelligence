import numpy as np
import matplotlib.pyplot as plt
import math
%matplotlib inline

# ---------- helper functions (these were inside utils.py) ----------
def load_data(filename):
    data = np.loadtxt(filename, delimiter=",")
    X = data[:, :2]
    y = data[:, 2]
    return X, y

def map_feature(X1, X2):
    X1 = np.atleast_1d(X1)
    X2 = np.atleast_1d(X2)
    out = []
    for i in range(1, 7):
        for j in range(i + 1):
            out.append((X1 ** (i - j)) * (X2 ** j))
    return np.stack(out, axis=1)

def plot_data(X, y, pos_label="y=1", neg_label="y=0"):
    plt.plot(X[y == 1, 0], X[y == 1, 1], "k+", label=pos_label)
    plt.plot(X[y == 0, 0], X[y == 0, 1], "yo", label=neg_label)

def plot_decision_boundary(w, b, X, y):
    plot_data(X[:, 0:2], y)
    if X.shape[1] <= 2:
        plot_x = np.array([min(X[:, 0]), max(X[:, 0])])
        plot_y = (-1.0 / w[1]) * (w[0] * plot_x + b)
        plt.plot(plot_x, plot_y, c="b")
    else:
        u = np.linspace(-1, 1.5, 50)
        v = np.linspace(-1, 1.5, 50)
        z = np.zeros((len(u), len(v)))
        for i in range(len(u)):
            for j in range(len(v)):
                z[i, j] = sigmoid(np.dot(map_feature(u[i], v[j]), w)[0] + b)
        plt.contour(u, v, z.T, levels=[0.5], colors="g")
        
# ---------- Exercise 1: sigmoid ----------
def sigmoid(z):
    return 1 / (1 + np.exp(-z))

# ---------- Exercise 2: cost ----------
def compute_cost(X, y, w, b, *argv):
    m, n = X.shape
    f = sigmoid(np.dot(X, w) + b)
    loss = -y * np.log(f) - (1 - y) * np.log(1 - f)
    return np.sum(loss) / m

# ---------- Exercise 3: gradient ----------
def compute_gradient(X, y, w, b, *argv):
    m, n = X.shape
    f = sigmoid(np.dot(X, w) + b)
    dj_db = np.sum(f - y) / m
    dj_dw = np.dot(X.T, (f - y)) / m
    return dj_db, dj_dw

# ---------- gradient descent (given by the lab) ----------
def gradient_descent(X, y, w_in, b_in, cost_function, gradient_function, alpha, num_iters, lambda_):
    J_history = []
    for i in range(num_iters):
        dj_db, dj_dw = gradient_function(X, y, w_in, b_in, lambda_)
        w_in = w_in - alpha * dj_dw
        b_in = b_in - alpha * dj_db
        J_history.append(cost_function(X, y, w_in, b_in, lambda_))
        if i % math.ceil(num_iters / 10) == 0 or i == (num_iters - 1):
            print(f"Iteration {i:4}: Cost {float(J_history[-1]):8.2f} ")
    return w_in, b_in, J_history

# ---------- Exercise 4: predict ----------
def predict(X, w, b):
    f = sigmoid(np.dot(X, w) + b)
    return np.where(f >= 0.5, 1, 0)

# ---------- Exercise 5: regularized cost ----------
def compute_cost_reg(X, y, w, b, lambda_=1):
    m, n = X.shape
    return compute_cost(X, y, w, b) + (lambda_ / (2 * m)) * np.sum(np.square(w))

# ---------- Exercise 6: regularized gradient ----------
def compute_gradient_reg(X, y, w, b, lambda_=1):
    m, n = X.shape
    dj_db, dj_dw = compute_gradient(X, y, w, b)
    return dj_db, dj_dw + (lambda_ / m) * w

# ================= PART2: LOGISTIC REGRESSION =================
X_train, y_train = load_data("ex2data1.txt")
print("Part 2 shapes:", X_train.shape, y_train.shape)
print("Cost at zeros:", compute_cost(X_train, y_train, np.zeros(2), 0.))

np.random.seed(1)
initial_w = 0.01 * (np.random.rand(2) - 0.5)
w, b, J = gradient_descent(X_train, y_train, initial_w, -8,
                           compute_cost, compute_gradient, 0.001, 10000, 0)
plot_decision_boundary(w, b, X_train, y_train)
plt.xlabel("Exam 1 score"); plt.ylabel("Exam 2 score")
plt.legend(loc="upper right"); plt.show()
p = predict(X_train, w, b)
print("Part 2 Train Accuracy: %f" % (np.mean(p == y_train) * 100))

# ================= PART 3: microchips:REGULARIZED LOGISTIC REGRESSION =================
X_train, y_train = load_data("ex2data2.txt")
X_mapped = map_feature(X_train[:, 0], X_train[:, 1])
print("Part 3 mapped shape:", X_mapped.shape)

np.random.seed(1)
initial_w = np.random.rand(X_mapped.shape[1]) - 0.5
w, b, J = gradient_descent(X_mapped, y_train, initial_w, 1.,
                           compute_cost_reg, compute_gradient_reg, 0.01, 10000, 0.01)
plot_decision_boundary(w, b, X_mapped, y_train)
plt.xlabel("Microchip Test 1"); plt.ylabel("Microchip Test 2")
plt.legend(loc="upper right"); plt.show()
p = predict(X_mapped, w, b)
print("Part 3 Train Accuracy: %f" % (np.mean(p == y_train) * 100))

