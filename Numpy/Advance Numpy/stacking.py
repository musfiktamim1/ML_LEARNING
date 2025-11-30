"""
combine array
vertical -> vstack()
horizontral -> hstack()
"""
import numpy as np

arr1 = np.arange(1,10).reshape((3,3))
arr2 = np.arange(11,20).reshape((3,3))

new_vstack_array = np.vstack((arr1,arr2))
new_hstack_array = np.hstack((arr1,arr2))
print(arr1,arr2)
print("")
print(new_vstack_array)
print("")
print(new_hstack_array)