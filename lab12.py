# ============================================================
# AI LAB 12
# Neural Networks for Handwritten Digit Recognition
# Binary Classification: 0 and 1
# ============================================================


# ------------------------------------------------------------
# PART 1: IMPORT LIBRARIES
# ------------------------------------------------------------

import numpy as np
import tensorflow as tf
import matplotlib.pyplot as plt

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense


# Reduce unnecessary TensorFlow messages
import logging
logging.getLogger("tensorflow").setLevel(logging.ERROR)


# ------------------------------------------------------------
# PART 2: DEFINE SIGMOID ACTIVATION FUNCTION
# ------------------------------------------------------------

def sigmoid(z):
    # Sigmoid converts a value into a probability between 0 and 1
    z = np.clip(z, -500, 500)
    return 1 / (1 + np.exp(-z))


# ------------------------------------------------------------
# PART 3: LOAD DATASET
# ------------------------------------------------------------

# First try to load the original dataset provided with the lab.
# The course dataset uses the load_data() function from autils.py.

try:
    from autils import load_data

    X, y = load_data()

    print("Original lab dataset loaded successfully.")

except ImportError:

    # If autils.py is not available, use TensorFlow's MNIST dataset.
    # We select 500 zero images and 500 one images.

    print("autils.py not found. Loading MNIST dataset instead.")

    (x_train, y_train), (_, _) = tf.keras.datasets.mnist.load_data()

    # Select 500 images of digit zero
    zeros = x_train[y_train == 0][:500]

    # Select 500 images of digit one
    ones = x_train[y_train == 1][:500]

    # Combine the images
    images = np.concatenate((zeros, ones), axis=0)

    # Create labels: 0 for zeros and 1 for ones
    labels = np.concatenate((
        np.zeros(500),
        np.ones(500)
    ))

    # Resize images from 28x28 to 20x20
    images = tf.image.resize(
        images[..., np.newaxis],
        (20, 20)
    ).numpy()

    # Normalize pixel values between 0 and 1
    images = images / 255.0

    # Convert each 20x20 image into a 400-value vector
    X = images.reshape(1000, 400)

    # Convert labels into a column vector
    y = labels.reshape(1000, 1)


# Ensure the data has the correct format
X = np.asarray(X, dtype=np.float32)
y = np.asarray(y, dtype=np.float32).reshape(-1, 1)

print("\nDataset Information")
print("-------------------")
print("Shape of X:", X.shape)
print("Shape of y:", y.shape)
print("Number of training examples:", X.shape[0])


# ------------------------------------------------------------
# PART 4: EXAMINE THE DATASET
# ------------------------------------------------------------

# Display the first example of X
print("\nFirst element of X:")
print(X[0])

# Display the first and last labels
print("\nFirst label:", y[0, 0])
print("Last label:", y[-1, 0])


# ------------------------------------------------------------
# PART 5: VISUALIZE THE ORIGINAL DATASET
# ------------------------------------------------------------

# Display 64 randomly selected handwritten digit images

m, n = X.shape

fig, axes = plt.subplots(8, 8, figsize=(8, 8))
fig.tight_layout(pad=0.5)

for ax in axes.flat:

    # Select a random training example
    random_index = np.random.randint(m)

    # Convert the 400 values back into a 20x20 image
    image = X[random_index].reshape(20, 20).T

    # Display the image
    ax.imshow(image, cmap="gray")

    # Display the actual label
    ax.set_title(int(y[random_index, 0]))

    ax.axis("off")

plt.suptitle("Original Handwritten Digit Images")
plt.show()


# ============================================================
# EXERCISE 1: TENSORFLOW / KERAS NEURAL NETWORK
# ============================================================


print("\n====================================")
print("EXERCISE 1: TENSORFLOW NEURAL NETWORK")
print("====================================")


# ------------------------------------------------------------
# PART 6: CREATE THE NEURAL NETWORK
# ------------------------------------------------------------

model = Sequential([

    # Input layer: 400 input features
    tf.keras.Input(shape=(400,)),

    # First hidden layer: 25 neurons
    Dense(25, activation="sigmoid", name="layer1"),

    # Second hidden layer: 15 neurons
    Dense(15, activation="sigmoid", name="layer2"),

    # Output layer: 1 neuron
    Dense(1, activation="sigmoid", name="layer3")

], name="my_model")


# Display the model architecture
print("\nNeural Network Summary:")
model.summary()


# ------------------------------------------------------------
# PART 7: CALCULATE NUMBER OF PARAMETERS
# ------------------------------------------------------------

L1_num_params = 400 * 25 + 25
L2_num_params = 25 * 15 + 15
L3_num_params = 15 * 1 + 1

print("\nNumber of Parameters:")
print("Layer 1:", L1_num_params)
print("Layer 2:", L2_num_params)
print("Layer 3:", L3_num_params)

print("Total Parameters:",
      L1_num_params + L2_num_params + L3_num_params)


# ------------------------------------------------------------
# PART 8: EXAMINE WEIGHTS AND BIASES
# ------------------------------------------------------------

# Extract the three layers
layer1, layer2, layer3 = model.layers

# Extract weights and biases from each layer
W1, b1 = layer1.get_weights()
W2, b2 = layer2.get_weights()
W3, b3 = layer3.get_weights()

print("\nWeight and Bias Shapes:")

print("W1:", W1.shape, "b1:", b1.shape)
print("W2:", W2.shape, "b2:", b2.shape)
print("W3:", W3.shape, "b3:", b3.shape)


# ------------------------------------------------------------
# PART 9: COMPILE AND TRAIN THE MODEL
# ------------------------------------------------------------

model.compile(

    # Binary crossentropy is used for binary classification
    loss=tf.keras.losses.BinaryCrossentropy(),

    # Adam optimizer updates the weights
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.001)
)


print("\nTraining Neural Network...")

# Train the model for 20 epochs
history = model.fit(
    X,
    y,
    epochs=20,
    verbose=1
)


# ------------------------------------------------------------
# PART 10: MAKE PREDICTIONS USING TENSORFLOW
# ------------------------------------------------------------

print("\nTensorFlow Predictions:")

# Predict the first image
prediction_zero = model.predict(
    X[0].reshape(1, 400),
    verbose=0
)

# Predict the 501st image
prediction_one = model.predict(
    X[500].reshape(1, 400),
    verbose=0
)

print("Prediction for first image:", prediction_zero)
print("Prediction for 501st image:", prediction_one)


# Convert probabilities into final class predictions
yhat_zero = int(prediction_zero[0, 0] >= 0.5)
yhat_one = int(prediction_one[0, 0] >= 0.5)

print("Predicted class for first image:", yhat_zero)
print("Predicted class for 501st image:", yhat_one)


# ------------------------------------------------------------
# PART 11: DISPLAY TENSORFLOW PREDICTIONS
# ------------------------------------------------------------

fig, axes = plt.subplots(8, 8, figsize=(8, 8))
fig.tight_layout(pad=0.5)

for ax in axes.flat:

    random_index = np.random.randint(m)

    # Reshape the image
    image = X[random_index].reshape(20, 20).T

    # Predict the digit using TensorFlow
    prediction = model.predict(
        X[random_index].reshape(1, 400),
        verbose=0
    )

    # Apply threshold of 0.5
    predicted_label = int(prediction[0, 0] >= 0.5)

    # Display the image
    ax.imshow(image, cmap="gray")

    # Display actual label and predicted label
    ax.set_title(
        f"{int(y[random_index, 0])}, {predicted_label}"
    )

    ax.axis("off")

plt.suptitle("Actual Label, TensorFlow Prediction")
plt.show()


# ============================================================
# EXERCISE 2: NUMPY NEURAL NETWORK
# ============================================================


print("\n================================")
print("EXERCISE 2: NUMPY IMPLEMENTATION")
print("================================")


# ------------------------------------------------------------
# PART 12: CREATE MY_DENSE FUNCTION
# ------------------------------------------------------------

def my_dense(a_in, W, b, g):

    """
    Computes the output of a single dense layer.

    a_in = Input values
    W    = Weight matrix
    b    = Bias values
    g    = Activation function

    Returns the output of the layer.
    """

    # Number of neurons in the layer
    units = W.shape[1]

    # Create an array to store the output
    a_out = np.zeros(units)

    # Calculate output for each neuron
    for j in range(units):

        # Calculate weighted sum and add bias
        z = np.dot(W[:, j], a_in) + b[j]

        # Apply sigmoid activation function
        a_out[j] = g(z)

    return a_out


# ------------------------------------------------------------
# PART 13: TEST MY_DENSE FUNCTION
# ------------------------------------------------------------

# Create sample input values
x_test = 0.1 * np.arange(1, 3, 1).reshape(2,)

# Create sample weights
W_test = 0.1 * np.arange(1, 7, 1).reshape(2, 3)

# Create sample biases
b_test = 0.1 * np.arange(1, 4, 1).reshape(3,)

# Calculate output
A_test = my_dense(x_test, W_test, b_test, sigmoid)

print("\nOutput of my_dense:")
print(A_test)


# ------------------------------------------------------------
# PART 14: CREATE NUMPY SEQUENTIAL NEURAL NETWORK
# ------------------------------------------------------------

def my_sequential(x, W1, b1, W2, b2, W3, b3):

    # Pass input through first hidden layer
    a1 = my_dense(x, W1, b1, sigmoid)

    # Pass first layer output through second layer
    a2 = my_dense(a1, W2, b2, sigmoid)

    # Pass second layer output through output layer
    a3 = my_dense(a2, W3, b3, sigmoid)

    return a3


# ------------------------------------------------------------
# PART 15: COPY TRAINED WEIGHTS FROM TENSORFLOW
# ------------------------------------------------------------

# Use the already trained weights and biases
W1_tmp, b1_tmp = layer1.get_weights()
W2_tmp, b2_tmp = layer2.get_weights()
W3_tmp, b3_tmp = layer3.get_weights()


# ------------------------------------------------------------
# PART 16: MAKE PREDICTIONS USING NUMPY
# ------------------------------------------------------------

print("\nNumPy Predictions:")

# Predict the first image
prediction = my_sequential(
    X[0], W1_tmp, b1_tmp,
    W2_tmp, b2_tmp, W3_tmp, b3_tmp
)

yhat = int(prediction[0] >= 0.5)

print("Predicted:", yhat, "Actual:", int(y[0, 0]))


# Predict the 501st image
prediction = my_sequential(
    X[500], W1_tmp, b1_tmp,
    W2_tmp, b2_tmp, W3_tmp, b3_tmp
)

yhat = int(prediction[0] >= 0.5)

print("Predicted:", yhat, "Actual:", int(y[500, 0]))


# ------------------------------------------------------------
# PART 17: VISUALIZE NUMPY PREDICTIONS
# ------------------------------------------------------------

fig, axes = plt.subplots(8, 8, figsize=(8, 8))
fig.tight_layout(pad=0.5)

for ax in axes.flat:

    random_index = np.random.randint(m)

    # Reshape the selected image
    image = X[random_index].reshape(20, 20).T

    # Predict using the NumPy neural network
    my_prediction = my_sequential(
        X[random_index],
        W1_tmp, b1_tmp,
        W2_tmp, b2_tmp,
        W3_tmp, b3_tmp
    )

    my_yhat = int(my_prediction[0] >= 0.5)

    # Predict using the TensorFlow neural network
    tf_prediction = model.predict(
        X[random_index].reshape(1, 400),
        verbose=0
    )

    tf_yhat = int(tf_prediction[0, 0] >= 0.5)

    # Display the image
    ax.imshow(image, cmap="gray")

    # Display actual, TensorFlow and NumPy predictions
    ax.set_title(
        f"{int(y[random_index, 0])},{tf_yhat},{my_yhat}"
    )

    ax.axis("off")

plt.suptitle("Actual, TensorFlow, NumPy Predictions")
plt.show()


# ============================================================
# EXERCISE 3: VECTORIZED NUMPY IMPLEMENTATION (OPTIONAL)
# ============================================================


print("\n======================================")
print("EXERCISE 3: VECTORIZED NUMPY MODEL")
print("======================================")


# ------------------------------------------------------------
# PART 18: CREATE MY_DENSE_V FUNCTION
# ------------------------------------------------------------

def my_dense_v(A_in, W, b, g):

    """
    Computes the output of a dense layer
    for multiple training examples at once.

    A_in = Input matrix
    W    = Weight matrix
    b    = Bias vector
    g    = Activation function
    """

    # Multiply input matrix by weight matrix
    Z = np.matmul(A_in, W) + b

    # Apply activation function to all outputs
    A_out = g(Z)

    return A_out


# ------------------------------------------------------------
# PART 19: TEST VECTORIZED DENSE FUNCTION
# ------------------------------------------------------------

X_test = 0.1 * np.arange(1, 9, 1).reshape(4, 2)

W_test = 0.1 * np.arange(1, 7, 1).reshape(2, 3)

b_test = 0.1 * np.arange(1, 4, 1).reshape(1, 3)

# Calculate outputs for four examples together
A_test = my_dense_v(X_test, W_test, b_test, sigmoid)

print("\nVectorized Dense Layer Output:")
print(A_test)


# ------------------------------------------------------------
# PART 20: CREATE VECTORIZED SEQUENTIAL NETWORK
# ------------------------------------------------------------

def my_sequential_v(X, W1, b1, W2, b2, W3, b3):

    # First layer
    A1 = my_dense_v(X, W1, b1, sigmoid)

    # Second layer
    A2 = my_dense_v(A1, W2, b2, sigmoid)

    # Output layer
    A3 = my_dense_v(A2, W3, b3, sigmoid)

    return A3


# ------------------------------------------------------------
# PART 21: PREDICT ALL TRAINING EXAMPLES
# ------------------------------------------------------------

# Use the trained TensorFlow weights
W1_tmp, b1_tmp = layer1.get_weights()
W2_tmp, b2_tmp = layer2.get_weights()
W3_tmp, b3_tmp = layer3.get_weights()

# Predict all 1000 examples together
Prediction = my_sequential_v(
    X,
    W1_tmp, b1_tmp,
    W2_tmp, b2_tmp,
    W3_tmp, b3_tmp
)

print("\nShape of all predictions:")
print(Prediction.shape)


# ------------------------------------------------------------
# PART 22: APPLY CLASSIFICATION THRESHOLD
# ------------------------------------------------------------

# Convert probabilities into 0 or 1
Yhat = (Prediction >= 0.5).astype(int)

print("\nPredictions:")
print("First image:", Yhat[0, 0])
print("501st image:", Yhat[500, 0])


# Calculate accuracy
accuracy = np.mean(Yhat == y) * 100

print("\nOverall Training Accuracy:", accuracy, "%")


# ------------------------------------------------------------
# PART 23: VISUALIZE VECTORIZED PREDICTIONS
# ------------------------------------------------------------

fig, axes = plt.subplots(8, 8, figsize=(8, 8))
fig.tight_layout(pad=0.5)

for ax in axes.flat:

    random_index = np.random.randint(m)

    # Reshape image
    image = X[random_index].reshape(20, 20).T

    # Display image
    ax.imshow(image, cmap="gray")

    # Display actual label and predicted label
    ax.set_title(
        f"{int(y[random_index, 0])}, {Yhat[random_index, 0]}"
    )

    ax.axis("off")

plt.suptitle("Actual Label, Vectorized Prediction")
plt.show()


# ------------------------------------------------------------
# PART 24: DISPLAY A MISCLASSIFIED IMAGE
# ------------------------------------------------------------

# Find indices where actual and predicted labels differ
errors = np.where(y.flatten() != Yhat.flatten())[0]

if len(errors) > 0:

    # Select the first incorrectly classified image
    random_index = errors[0]

    # Reshape image
    image = X[random_index].reshape(20, 20).T

    # Display incorrectly classified image
    plt.figure(figsize=(3, 3))

    plt.imshow(image, cmap="gray")

    plt.title(
        f"Actual: {int(y[random_index, 0])}, "
        f"Predicted: {Yhat[random_index, 0]}"
    )

    plt.axis("off")
    plt.show()

    print("\nNumber of incorrectly classified images:", len(errors))

else:

    print("\nNo incorrectly classified images found!")


# ============================================================
# END OF LAB 12
# ============================================================

print("\nLab 12 Completed Successfully!")
