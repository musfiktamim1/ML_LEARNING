"""
flattening means multi daimantion array to 1d array

.ravel() -> views -> view means effect on main array
.flatten() -> copy -> copy means return new array of main copy with operation
"""

import numpy as np

arr = np.array([[1,2],[3,4],[5,6]])

arr_ravel = arr.ravel()
arr_flatten = arr.flatten()

print(arr)
print(arr_ravel)
print(arr_flatten)