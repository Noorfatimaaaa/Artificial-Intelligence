import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
%matplotlib inline

# ================= SETTINGS =================
CSV_FILE  = "Social_Network_Ads.csv"
FEATURE_1 = "Age"
FEATURE_2 = "EstimatedSalary"
TARGET    = "Purchased"          # already 0 or 1
THRESHOLD = None
# ============================================

# ---------- load the CSV ----------
df = pd.read_csv(CSV_FILE)
df.columns = df.columns.str.strip()
df = df[[FEATURE_1, FEATURE_2, TARGET]].dropna()
X_raw = df[[FEATURE_1, FEATURE_2]].values.astype(float)
y = df[TARGET].values.astype(float)
if THRESHOLD is not None:
    y = (y >= THRESHOLD).astype(float)
X = 2 * (X_raw - X_raw.min(0)) / (X_raw.max(0) - X_raw.min(0)) - 1     # scale features to -1...1
print("Rows:", len(y), "| Purchased (1):", int(y.sum()), "| Not purchased (0):", int(len(y) - y.sum()))

# ---------- same functions as the lab ----------
def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def compute_cost(X, y, w, b, *args):
    f = sigmoid(X @ w + b)
    return np.mean(-y * np.log(f) - (1 - y) * np.log(1 - f))

def compute_gradient(X, y, w, b, *args):
    f = sigmoid(X @ w + b)
    return np.mean(f - y), X.T @ (f - y) / len(y)

def predict(X, w, b):
    return (sigmoid(X @ w + b) >= 0.5).astype(int)

def compute_cost_reg(X, y, w, b, lambda_=1):
    return compute_cost(X, y, w, b) + lambda_ / (2 * len(y)) * np.sum(w ** 2)

def compute_gradient_reg(X, y, w, b, lambda_=1):
    dj_db, dj_dw = compute_gradient(X, y, w, b)
    return dj_db, dj_dw + lambda_ / len(y) * w

def map_feature(x1, x2):
    x1, x2 = np.atleast_1d(x1), np.atleast_1d(x2)
    return np.stack([(x1 ** (i - j)) * (x2 ** j) for i in range(1, 7) for j in range(i + 1)], axis=1)

def gradient_descent(X, y, w, b, cost_fn, grad_fn, alpha, iters, lambda_):
    for i in range(iters):
        dj_db, dj_dw = grad_fn(X, y, w, b, lambda_)
        w, b = w - alpha * dj_dw, b - alpha * dj_db
        if i % 2000 == 0 or i == iters - 1:
            print(f"  iteration {i:5d}   cost = {cost_fn(X, y, w, b, lambda_):.4f}")
    return w, b

def plot_boundary(w, b, X, y, title):
    plt.plot(X[y == 1, 0], X[y == 1, 1], "k+", label="Purchased")
    plt.plot(X[y == 0, 0], X[y == 0, 1], "yo", label="Not purchased")
    if X.shape[1] == 2:
        x = np.array([X[:, 0].min(), X[:, 0].max()])
        plt.plot(x, -(w[0] * x + b) / w[1], "b")
    else:
        u = np.linspace(-1.1, 1.1, 60)
        z = np.array([[sigmoid(map_feature(a, c) @ w + b)[0] for a in u] for c in u])
        plt.contour(u, u, z, levels=[0.5], colors="g")
    plt.title(title); plt.xlabel(FEATURE_1 + " (scaled)"); plt.ylabel(FEATURE_2 + " (scaled)")
    plt.legend(loc="upper left"); plt.show()

# ================= PART A: logistic regression =================
print("\nPART A: Logistic regression")
w, b = gradient_descent(X, y, np.zeros(2), 0., compute_cost, compute_gradient, 0.5, 5000, 0)
print("Train accuracy = %.1f%%" % (np.mean(predict(X, w, b) == y) * 100))
plot_boundary(w, b, X, y, "Part A: Decision boundary")

# ================= PART B: regularized logistic regression =================
print("\nPART B: Regularized logistic regression")
Xm = map_feature(X[:, 0], X[:, 1])
w, b = gradient_descent(Xm, y, np.zeros(27), 0., compute_cost_reg, compute_gradient_reg, 0.5, 5000, 0.01)
print("Train accuracy = %.1f%%" % (np.mean(predict(Xm, w, b) == y) * 100))
plot_boundary(w, b, Xm, y, "Part B: Non-linear decision boundary")
