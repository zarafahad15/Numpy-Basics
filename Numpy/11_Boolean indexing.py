import numpy as np
arr = np.array([1,2,3,4,5,6,7]) 
bool = arr>=3 #"Look at each element in arr, check if it’s greater than 3, and give me only the ones that are".
print('Unfiltered Array :\n',bool)
print('Filtered Array:\n',arr[bool])
