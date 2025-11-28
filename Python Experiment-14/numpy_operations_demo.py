import numpy as np

# Create an array and reshape it
arr = np.arange(12)  # [0, 1, 2, ..., 11]
reshaped = arr.reshape(3, 4)
print("Reshaped Array (3x4):")
print(reshaped)

# Resize the array (modifies in-place)
resized = np.resize(arr, (2, 6))
print("\nResized Array (2x6):")
print(resized)

# Generate evenly spaced numbers using linspace
lin = np.linspace(0, 1, 5)
print("\nLinspace (5 values from 0 to 1):")
print(lin)

# Create an identity matrix using eye
identity = np.eye(4)
print("\nIdentity Matrix (4x4):")
print(identity)

# Create an array of ones
ones_array = np.ones((2, 3))
print("\nArray of Ones (2x3):")
print(ones_array)