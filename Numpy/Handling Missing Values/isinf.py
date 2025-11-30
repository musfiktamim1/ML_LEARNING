#np.isinf(array)

import numpy as np

arr = np.array([1,2,np.inf,4,np.inf,np.inf])

print(np.isinf(arr))