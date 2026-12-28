import numpy as np

arr = np.array([2, 4, 6, 8, 10])

print(arr)
print(type(arr))

arr = np.array([1, 2, 3, 4, 5])

print(arr[2])

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])

print(arr[2:6])

arr = np.array([1, 2, 3, 4, 5])

print(arr.dtype)

arr = np.array([1, 2, 3, 4, 5], dtype="S")

print(arr)
print(arr.dtype)