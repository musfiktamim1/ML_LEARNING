#number of dimantion
#ndim

import numpy as np
arr = np.arange(1,11)
arr2d = np.full((5,4),7)
arr3d = np.array([[np.arange(1,6),np.arange(6,11),np.arange(11,16),np.arange(16,21)]])
print(arr)
print(arr2d)
print(arr3d)

print(arr.ndim)
print(arr2d.ndim)
print(arr3d.ndim)