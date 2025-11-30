"""
if axis is None then the array will be flatten
"""

import numpy as np

arr_2d = np.array([[1,2],[3,4]])

new_arr_zero = np.insert(arr_2d,2,[5,6],axis=0)
new_arr_one = np.insert(arr_2d,2,[5,6],axis=1)

print(arr_2d)
print(new_arr_zero)
print(new_arr_one)