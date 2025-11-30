#np.nan_to_num(arr,posinf=value,neginf=value)

import numpy as np

arr = np.array([1,2,np.inf,4,np.inf,np.inf])

print(np.isinf(arr))
print(np.nan_to_num(arr,posinf=1000,neginf=-1000).astype(int))