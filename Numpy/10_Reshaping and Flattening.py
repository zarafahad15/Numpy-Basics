import numpy as np
arr = np.arange(12) #multiply the rows nd co and check the number should be the same as in arange().
print('The original Array :\n',arr)
print('Reshaped array :\n',arr.reshape((2,6)) )#Changes the shape of the array from 1D (length 12) to 2D with 4 rows and 3 column
print('The Flattened Array :\n',arr.flatten()) 