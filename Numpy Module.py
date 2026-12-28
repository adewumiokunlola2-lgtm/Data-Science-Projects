import numpy as np

arr = np.array([1, 2, 3, 4, 5])

print(arr)
print(type(arr))

arr = np.array([1, 2, 3, 4])

print(arr[3])

arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr[1:5])

arr = np.array([1, 2, 3, 4])

print(arr.dtype)

# different type of code

arr = np.array([1, 2, 3, 4], dtype="S")

print(arr)
print(arr.dtype)