"""
.split()
.hsplit()
.vsplit()
"""
import numpy as np

arr = np.arange(1,11)
arr2 = np.arange(1,10).reshape((3,3))
print(arr)
print("")
print(np.split(arr,2))
print("")
print(np.hsplit(arr,2))
print("")
print(np.vsplit(arr2,arr2.__len__()))

