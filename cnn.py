import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras import layers, models
from tensorflow.keras.datasets import cifar10
from tensorflow.keras.utils import to_categorical

(x_train, y_train), (x_test, y_test) = cifar10.load_data()


# vehicle classes - airplanes, automobiles, ship, truck
vehicle_classes = [0, 1, 8, 9]
#animal classes - bird, cat, deer, dog, frog, horse
animal_classes = [2, 3, 4, 5, 6, 7]

# 4. Create binary labels
# Vehicles = 1
# Animals = 0

y_train_binary = [
    (1 if label in vehicle_classes else 0)
    for label in y_train.flatten()
]

y_test_binary = [
    (1 if label in vehicle_classes else 0)
    for label in y_test.flatten()
]



# 5. Convert lists to arrays using one-hot encoding

y_train_binary = to_categorical(y_train_binary, 2)

y_test_binary = to_categorical(y_test_binary, 2)

# 6. Normalize the image data

x_train, x_test = x_train / 255.0, x_test / 255.0

# 7. Define the CNN model

model = models.Sequential([

    # First convolutional layer
    # Applies 32 filters of size 3x3
    layers.Conv2D(


])        