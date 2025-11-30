#seting type of array 
#astype

import numpy as np

arronesfloat = np.ones(20)
arronesint = arronesfloat.astype(int)

print(arronesfloat)
print(arronesint)

print(arronesfloat.dtype)
print(arronesint.dtype)