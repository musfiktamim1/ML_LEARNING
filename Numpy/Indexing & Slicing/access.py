#accessing element from array
# arr[index]
#arr[rowindex][columnindex]

import numpy as np

arr = np.arange(1,11,2)
arr2 = np.array([np.arange(1,6),np.arange(6,11)])

print(arr)
print(arr2)

print(arr[2])
print(arr2[0][0])