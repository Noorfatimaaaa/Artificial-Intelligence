# ===== Lab 15: Decision Tree (complete code) =====
import numpy as np
import matplotlib.pyplot as plt

FEATURES = ["Brown Cap", "Tapering Stalk", "Solitary"]

# ----- Dataset (lab wala) -----
X_train = np.array([[1,1,1],[1,0,1],[1,0,0],[1,0,0],[1,1,1],
                    [0,1,1],[0,0,0],[1,0,1],[0,1,0],[1,0,0]])
y_train = np.array([1,1,0,0,1,0,0,1,1,0])
root_indices = list(range(10))


# ----- Exercise 1: Entropy -----
def compute_entropy(y):
    if len(y) == 0:
        return 0.0
    p = np.sum(y == 1) / len(y)          # edible ka fraction
    if p in [0, 1]:                      # pure node
        return 0.0
    return -p * np.log2(p) - (1 - p) * np.log2(1 - p)


# ----- Exercise 2: Split (1 = left, 0 = right) -----
def split_dataset(X, node_indices, feature):
    left = [i for i in node_indices if X[i, feature] == 1]
    right = [i for i in node_indices if X[i, feature] == 0]
    return left, right


# ----- Exercise 3: Information gain -----
def compute_information_gain(X, y, node_indices, feature):
    left, right = split_dataset(X, node_indices, feature)
    w_left = len(left) / len(node_indices)
    w_right = len(right) / len(node_indices)
    weighted = w_left * compute_entropy(y[left]) + w_right * compute_entropy(y[right])
    return compute_entropy(y[node_indices]) - weighted


# ----- Exercise 4: Best split -----
def get_best_split(X, y, node_indices):
    best_feature, best_gain = -1, 0
    for f in range(X.shape[1]):
        gain = compute_information_gain(X, y, node_indices, f)
        if gain > best_gain:
            best_feature, best_gain = f, gain
    return best_feature


# ----- Diagram banane ke helper functions -----
def box(ax, x, y, text, color="lightblue"):
    ax.text(x, y, text, ha="center", va="center", fontsize=11,
            bbox=dict(boxstyle="round,pad=0.7", fc=color, ec="black"))


def branch(ax, x1, y1, x2, y2, answer):
    ax.annotate("", xy=(x2, y2 + 0.07), xytext=(x1, y1 - 0.07),
                arrowprops=dict(arrowstyle="-|>", color="black"))
    ax.text((x1 + x2) / 2, (y1 + y2) / 2, answer, ha="center",
            bbox=dict(fc="white", ec="none"))


def canvas(title):
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.set(xlim=(0, 1), ylim=(0, 1), title=title)
    ax.axis("off")
    return ax


# Split diagram (Case 1 aur Case 2)
def plot_split(indices, feature, title):
    left, right = split_dataset(X_train, indices, feature)
    ax = canvas(title)
    box(ax, 0.5, 0.8, f"{FEATURES[feature]}?\n{indices}")
    box(ax, 0.22, 0.2, f"Left\n{left}", "wheat")
    box(ax, 0.78, 0.2, f"Right\n{right}", "wheat")
    branch(ax, 0.5, 0.8, 0.22, 0.2, "Yes (1)")
    branch(ax, 0.5, 0.8, 0.78, 0.2, "No (0)")
    plt.show()


# Final tree: Edible / Not Edible
def draw_tree(ax, indices, x, y_pos, width, depth):
    """Recursion se tree banata hai (max depth 2)."""
    f = get_best_split(X_train, y_train, indices) if depth < 2 else -1
    if f == -1:                                   # leaf node
        edible = np.mean(y_train[indices]) > 0.5
        box(ax, x, y_pos, f"{'Edible' if edible else 'Not Edible'}\n{indices}",
            "lightgreen" if edible else "salmon")
        return
    box(ax, x, y_pos, f"{FEATURES[f]}?\nEntropy = {compute_entropy(y_train[indices]):.2f}")
    children = split_dataset(X_train, indices, f)
    for child, cx, ans in zip(children, [x - width, x + width], ["Yes", "No"]):
        branch(ax, x, y_pos, cx, y_pos - 0.37, ans)
        draw_tree(ax, child, cx, y_pos - 0.37, width / 2, depth + 1)


# ===================== OUTPUT =====================
print("First 5 of X_train:\n", X_train[:5])
print("First 5 of y_train:", y_train[:5])
print("Shape of X_train:", X_train.shape)
print("Shape of y_train:", y_train.shape)
print("Training examples:", len(X_train))
print("\nEntropy at root node:", compute_entropy(y_train))

for name, indices in [("CASE 1", root_indices), ("CASE 2", [0, 2, 4, 6, 8])]:
    left, right = split_dataset(X_train, indices, 0)
    print(f"\n{name}\nLeft indices: {left}\nRight indices: {right}")
    plot_split(indices, 0, f"{name}: Splitting on Brown Cap")

gains = [compute_information_gain(X_train, y_train, root_indices, f) for f in range(3)]
print()
for name, gain in zip(FEATURES, gains):
    print(f"Information gain ({name}): {gain}")
print("Best feature to split on:", get_best_split(X_train, y_train, root_indices))

# Graph 1: Entropy curve
p = np.linspace(0.001, 0.999, 300)
plt.plot(p, -p*np.log2(p) - (1-p)*np.log2(1-p))
plt.scatter(0.5, compute_entropy(y_train), color="red", label="Root node")
plt.title("Entropy")
plt.xlabel("p (fraction of edible)")
plt.ylabel("H(p)")
plt.legend()
plt.show()

# Graph 2: Information gain
bars = plt.bar(FEATURES, gains, color=["gray", "gray", "green"])
plt.bar_label(bars, fmt="%.4f")
plt.title("Information Gain at Root")
plt.show()

# Graph 3: Decision tree
draw_tree(canvas("Decision Tree (max depth = 2)"), root_indices, 0.5, 0.88, 0.25, 0)
plt.show()
