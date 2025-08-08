import numpy as np
# Save to disk
a = np.array([1,2,3,4,5,6])
np.save('my_array.py', a)
# Load from disk
loaded = np.load('my_array.npy')
print("Loaded array:", loaded)
