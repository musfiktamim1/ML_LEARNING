"""
np.concatenate((arr1,arr2),axis=(None/0/1))
axis = 0 mean vertiacal
axis = 1 mean horizontral
"""
import numpy as np

arr1 = np.arange(1,5)
arr2 = np.arange(5,9)

new_arr_default = np.concatenate((arr1,arr2))
print(arr1,arr2)
print(new_arr_default)