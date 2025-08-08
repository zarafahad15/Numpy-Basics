import numpy as np

arr = np.array([10, 20, 30, 40, 50])
print("First element:", arr[1])
print("Last element:", arr[-1])
print("Slice from index 1 to 3:", arr[1:4]) #always write 1 number greater than ur desire num like 4

matrix = np.array([[1, 2, 3], [4, 5, 6]])
print("Element at row 1, col 2:", matrix[1, 2])
print("First row:", matrix[0])
print("All rows, second column:",  matrix[:,2]) #The line prints the entire second column of the variable(matrix).The syntax means all rows col 1