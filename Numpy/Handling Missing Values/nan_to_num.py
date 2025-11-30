#np.nan_to_nam(array,nan=value) default 0
import numpy as np

arr = np.array([1,2,np.nan,4,np.nan,np.nan])

print(np.isnan(arr))
print(np.nan_to_num(arr))
print(np.nan_to_num(arr,nan=10))