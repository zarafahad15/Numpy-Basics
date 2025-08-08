import numpy as np # Importing NumPy library

# Creating an array with zeros
zeros = np.zeros((2, 3)) #2 rows 3 coloumn
print("Array of zeros:\n", zeros)

# Creating an array with ones
ones = np.ones((2, 1))  # 2 rows 1 coloumn
print("Array of ones :\n", ones)

# Creating an array with a range of values
range_arr = np.arange(0, 10,2) #0 is the starting point and 10 is the ending point(always write 1 step forward and 2 is the value which we want to add each time
print("Range array:", range_arr)
'''
# making a function
def table_of_number(num):
    starting = 0
    ending = (num*10) +1 #→ You want to go up to num × 10, but since np.arange() excludes the stop value, you added +1 to include it.
    import numpy as np
    table = np.arange(starting, ending,num) # This creates values from starting to ending, increasing by num each time.
    print(table)
    return table
table_of_number(8)
'''

def table_number(num):
    starting = 0
    ending = (num*10)+1 # ending is 51
    table = np.arange(starting,ending,num)
    print(table)
    return table

table_number(4)

                      