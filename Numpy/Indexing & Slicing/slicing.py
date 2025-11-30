#slicing
#arr[start:stop:step]
#if step is -1 its will be do reversed
import numpy as np

arr = np.arange(1,11)

print(arr)
print(arr[1])
print(arr[0:5])
print(arr[::2])
print(arr[::-1])