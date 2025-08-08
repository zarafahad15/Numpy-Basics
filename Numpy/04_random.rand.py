import numpy as np
r = np.random.rand(3,2) # we want random decimal numbers from 0 to 1(this function has default 0 and 1) on 3 rows and  2 coloumns. 
'''Function	         Output type	                Range
np.random.rand()	Floating-point numbers	0 (inclusive) to 1 (exclusive)'''
print('Random decimal numbers from 0 to 1 :\n',r)

# Creating an array of random integers between a range
rand_int_arr = np.random.randint(10,51, size = (3,3) )# we want random int between 10 and 50 with 3 rows and 3 coloumns
print("Random integer array (10 to 50):\n", rand_int_arr) #Each number is a random integer ≥10 and <50, arranged in 3 rows and 3 columns.
