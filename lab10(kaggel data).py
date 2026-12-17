#Exercise 1: compute_cost:
import numpy as np

def load_data(path="salary_data.csv"):
    data = np.loadtxt(path, delimiter=",", skiprows=1)   # skip header row
    return data[:, 0], data[:, 1] / 1000                 # x = years, y = salary in $1000s

def compute_cost(x, y, w, b):
    m = x.shape[0]
    total_cost = 0

    for i in range(m):
        f_wb = w * x[i] + b
        total_cost += (f_wb - y[i]) ** 2
    total_cost = total_cost / (2 * m)

    return total_cost

x_train, y_train = load_data()
print("Shape of x_train:", x_train.shape, "| shape of y_train:", y_train.shape)

cost = compute_cost(x_train, y_train, 2, 1)
print(type(cost))
print(f"Cost at initial w: {cost:.3f}")      # 2303.837


#Exercise 2: compute_gradient:
import numpy as np

def load_data(path="salary_data.csv"):
    data = np.loadtxt(path, delimiter=",", skiprows=1)
    return data[:, 0], data[:, 1] / 1000

def compute_gradient(x, y, w, b):
    m = x.shape[0]
    dj_dw = 0
    dj_db = 0

    for i in range(m):
        f_wb = w * x[i] + b
        err = f_wb - y[i]
        dj_db += err
        dj_dw += err * x[i]
    dj_dw = dj_dw / m
    dj_db = dj_db / m

    return dj_dw, dj_db

x_train, y_train = load_data()

dj_dw, dj_db = compute_gradient(x_train, y_train, 0, 0)
print("Gradient at initial w, b (zeros):", dj_dw, dj_db)      # -477.3987  -76.003

dj_dw, dj_db = compute_gradient(x_train, y_train, 0.2, 0.2)
print("Gradient at test w, b:", dj_dw, dj_db)                 # -469.1327  -74.7403


#Section 2.6: Gradient descent, plots and predictions:
import copy
import math
import numpy as np
import matplotlib.pyplot as plt

%matplotlib inline

def load_data(path="salary_data.csv"):
    data = np.loadtxt(path, delimiter=",", skiprows=1)
    return data[:, 0], data[:, 1] / 1000

def compute_cost(x, y, w, b):
    m = x.shape[0]
    return (1 / (2 * m)) * np.sum((np.dot(x, w) + b - y) ** 2)

def compute_gradient(x, y, w, b):
    m = x.shape[0]
    yp = np.dot(x, w) + b
    dj_db = (1 / m) * np.sum(yp - y)
    dj_dw = (1 / m) * np.sum((yp - y) * x)
    return dj_dw, dj_db

def gradient_descent(x, y, w_in, b_in, cost_function, gradient_function,
                     alpha, num_iters):
    J_history, w_history = [], []
    w = copy.deepcopy(w_in)
    b = b_in

    for i in range(num_iters):
        dj_dw, dj_db = gradient_function(x, y, w, b)
        w = w - alpha * dj_dw
        b = b - alpha * dj_db

        J_history.append(cost_function(x, y, w, b))
        if i % math.ceil(num_iters / 10) == 0:
            w_history.append(w)
            print(f"Iteration {i:5}: Cost {float(J_history[-1]):8.2f}")

    return w, b, J_history, w_history


x_train, y_train = load_data()

initial_w, initial_b = 0.0, 0.0
iterations, alpha = 10000, 0.02
w, b, J_hist, _ = gradient_descent(x_train, y_train, initial_w, initial_b,
                                   compute_cost, compute_gradient,
                                   alpha, iterations)
print("w,b found by gradient descent:", w, b)

# Predictions on the training set
m = x_train.shape[0]
predicted = np.zeros(m)
for i in range(m):
    predicted[i] = w * x_train[i] + b

# Plot 1: linear fit
plt.figure()
plt.plot(x_train, predicted, c="b")
plt.scatter(x_train, y_train, marker="x", c="r")
plt.title("Salary vs. Years of Experience")
plt.ylabel("Salary in $1,000s")
plt.xlabel("Years of Experience")
plt.show()

# Plot 2: cost vs iteration
plt.figure()
plt.plot(J_hist)
plt.title("Cost J(w,b) vs. iteration")
plt.xlabel("Iteration")
plt.ylabel("Cost")
plt.show()

# Predictions for new values
predict1 = 3.5 * w + b
print("For 3.5 years experience, we predict a salary of $%.2f" % (predict1 * 1000))
predict2 = 7.0 * w + b
print("For 7.0 years experience, we predict a salary of $%.2f" % (predict2 * 1000))
