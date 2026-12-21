# Install: pip install tensorflow numpy matplotlib mlxtend pillow
# %% 1. Packages
# Lab 13: Handwritten digit recognition (0-9) with Neural Network
import numpy as np
import matplotlib.pyplot as plt
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
np.set_printoptions(precision=2)

# %% 2. ReLU activation (linear, sigmoid, relu ke graphs)
z = np.linspace(-5, 5, 200)
fig, axes = plt.subplots(1, 3, figsize=(12, 3))
for ax, (name, a) in zip(axes, [("Linear", z),
                                ("Sigmoid", 1 / (1 + np.exp(-z))),
                                ("ReLU", np.maximum(0, z))]):
    ax.plot(z, a)
    ax.set_title(name)
plt.show()

# %% 3. Softmax (Exercise 1)
def my_softmax(z):
    """Numbers ko probabilities mein badalta hai (total = 1)."""
    exp_z = np.exp(z)
    return exp_z / np.sum(exp_z)

z = np.array([1., 2., 3., 4.])
print("my_softmax(z):        ", my_softmax(z))
print("tensorflow softmax(z):", tf.nn.softmax(z).numpy())
plt.bar(["z=1", "z=2", "z=3", "z=4"], my_softmax(z))
plt.title("Softmax output")
plt.show()

# %% 4.2 Dataset: 5000 images, har image 20x20 = 400 pixels
# Koi file nahi chahiye: mlxtend ke andar 5000 MNIST digits hain
from mlxtend.data import mnist_data
from PIL import Image
A, t = mnist_data()                                   # 28x28 images
order = np.argsort(t, kind="stable")                  # 0 se 9 tak tarteeb
X = np.array([np.asarray(Image.fromarray(A[i].reshape(28, 28).astype(np.uint8))
              .resize((20, 20), Image.BILINEAR)).T.ravel() for i in order]) / 255.0
y = t[order].reshape(-1, 1)                           # labels
m = X.shape[0]
print("First y:", y[0, 0], " Last y:", y[-1, 0])
print("Shape of X:", X.shape)
print("Shape of y:", y.shape)

# 64 random images dikhana
rng = np.random.default_rng(1)
sample = rng.integers(m, size=64)

def show_grid(indices, titles, heading):
    fig, axes = plt.subplots(8, 8, figsize=(8, 8))
    for ax, i, t in zip(axes.flat, indices, titles):
        ax.imshow(X[i].reshape(20, 20).T, cmap="gray")
        ax.set_title(t, fontsize=10)
        ax.axis("off")
    fig.suptitle(heading, fontsize=14)
    fig.tight_layout()
    plt.show()

show_grid(sample, y[sample, 0], "Label, image")

# %% 4.4 Model (Exercise 2): 400 -> 25 -> 15 -> 10
tf.keras.utils.set_random_seed(1234)
model = Sequential([
    tf.keras.Input(shape=(400,)),
    Dense(25, activation="relu"),
    Dense(15, activation="relu"),
    Dense(10, activation="linear"),   # softmax loss ke andar lagta hai
], name="my_model")
model.summary()

# Weights ki shapes
for n, layer in enumerate(model.layers, 1):
    W, b = layer.get_weights()
    print(f"W{n} shape = {W.shape}, b{n} shape = {b.shape}")

# %% Training
model.compile(
    loss=tf.keras.losses.SparseCategoricalCrossentropy(from_logits=True),
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
)
history = model.fit(X, y, epochs=40, verbose=2)

# Loss graph
plt.plot(history.history["loss"])
plt.title("Training loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.show()

# %% Prediction: X[1015] ek "2" hai
image = X[1015]
plt.imshow(image.reshape(20, 20).T, cmap="gray")
plt.axis("off")
plt.show()
prediction = model.predict(image.reshape(1, 400), verbose=0)
prediction_p = tf.nn.softmax(prediction).numpy()
print("Logits:", prediction)
print("Probabilities:", prediction_p)
print(f"Total: {prediction_p.sum():.3f}")
print("Predicted digit:", np.argmax(prediction_p))
plt.bar(range(10), prediction_p[0])
plt.xticks(range(10))
plt.title("Har digit ki probability")
plt.show()

# %% Label vs prediction aur errors
yhat = np.argmax(model.predict(X, verbose=0), axis=1)
show_grid(sample, [f"{y[i,0]},{yhat[i]}" for i in sample], "Label, yhat")
errors = np.sum(yhat != y[:, 0])
print(f"{errors} errors out of {m} images")
print(f"Training accuracy: {100 * (1 - errors / m):.2f}%")
