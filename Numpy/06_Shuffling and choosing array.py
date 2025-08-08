# Shuffling an existing array 1D Array
import numpy as np
arr_to_shuffle = np.array([1, 2, 3, 4, 5])
np.random.shuffle(arr_to_shuffle)  # It modifies the array and doesn't return anything
print("Shuffled array:", arr_to_shuffle)

# Shufffling of 2D Array
arr2 = ([
        [1,2,3],
        [4,5,6],
        [7,8,9]
])
np.random.shuffle(arr2)
print(' Shuffled 2D Array:\n',arr2)

#Shuffling of 3D Array
arr3 = ([
       [[1,2,3],
        [4,5,6]],
        [[7,8,9],
        [10,11,12,],
        [13,14,15]]
])
np.random.shuffle(arr3)
print('Shuffled 3D Array :\n',arr3)
# Choosing random elements from a list/array
#np.random.choice(a, size=None, replace=True, p=None)
import numpy as np
choices = np.random.choice([20, 30, 10,40, 50], size=4 ,replace=False)  #if we dont wnat duplicates write replace=false and if we want we dont have to write cuz its by default True
'''By default, replace=True, so duplicates are allowed if we write size=False so there will be no duplicate
Use Case	        How to Do It
Pick random values	np.random.choice(list, size=n)
Avoid repeating values	replace=False
Choose with custom probabilities	Add p=[...]'''
print("Random choices from list:", choices)

#probability
choice2 = np.random.choice(['banana','apple','mango','cherry'],p=[0.5,0.2,0.2,0.1])#Add up to 1 means 0.3+0.2+0.2+0.3=1 it should be =<1
print('The probability of fruits :\n',choice2)