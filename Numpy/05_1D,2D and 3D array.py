import numpy as np
#creating 1D Array
arr = np.array([1,2,3])
b = arr[2]  # accessing items in 1D Array we dont need to index the row as it has only 1 row
print('b:',b)
print('Creating array w numpy :\n',arr)

#Creating 2D Array
arr2 = np.array([[4,5,6], # ROW 0
                [7,8,9],  # ROW 1
                [10,11,12]#ROW 2
                ,[13,14,15]]) #ROW 3
a = arr2[1][2] # [ROW1][COLOUMN2]  # get specific items [row,coloumn] in 2D Array
print(a)
print('creating 2D Array :\n',arr2)

#creating 3D array
arr3d = np.array([
    [
    [1,2,3],
    [4,5,6],
    [7,8,9]
    ],
    [
    [11,12,13],
    [14,15,16],
    [17,18,19]
    ]
])
print('Creating 3D Array:\n',arr3d)
print('for accessing specific item :\n',arr3d[0][2][1])
 #Get a specific row
a =arr2[1]
print('Get specific raw :',a)
