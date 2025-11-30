"""
np.insert(array,index,value,axis=(None/0/1))
index -
value -
axis -

axis - 0|1 -> 0 mean row | 1 mean column
"""

import numpy as np

arr = np.array([1,2,3,4,5])
new_arr = np.insert(arr,2,10)



print(arr)
print(new_arr)