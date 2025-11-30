import numpy as np

arr = np.arange(1,10).reshape((3,3))
new_arr_zero = np.delete(arr,0,axis=0)
new_arr_one = np.delete(arr,0,axis=1)

print(arr)
print(new_arr_zero)
print(new_arr_one)