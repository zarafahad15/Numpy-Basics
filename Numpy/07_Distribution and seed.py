# Creating an array with random normal distribution (mean=0, std=1)
import numpy as np
normal_arr = np.random.randn(100)
print("Random normal distribution array:", normal_arr)
# Setting a seed for reproducibility
import numpy as np
import random
np.random.seed(42) #by using seed it doesnt change th random numbers
seeded_arr = np.random.rand(1,2) #these are only rows and coloumns
print("Seeded random array:\n", seeded_arr)