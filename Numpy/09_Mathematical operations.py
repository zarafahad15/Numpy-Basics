import numpy as np
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print("Addition:", a + b)
print("Multiplication:", a * b)
print("Dot Product:", np.dot(a, b))
print("Mean:", np.mean(a)) #mean(avgerage)
print("Sum:", np.sum(b))
# Cross product of two vectors
cross_product = np.cross(a, b)
print("Cross Product:", cross_product)