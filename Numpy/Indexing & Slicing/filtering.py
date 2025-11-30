#filtering access
import numpy as np


arr = np.array([10,15,20,25,30,35,40])
print(arr)
print(arr[arr>20])
print(arr[arr<20])
print(arr[arr<=20])
print(arr[arr>=20])
print(arr[arr!=20])
print(arr[arr==20])