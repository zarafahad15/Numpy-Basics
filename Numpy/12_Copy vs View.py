import numpy as np
a = np.array([1, 2, 3])
b = a.view()
print("b as a view of a\n",b)
b[0] = 100
print("Original (view affected):", a)

c = a.copy()
c[1] = 200
print("Original (copy unaffected):", a)
print("C as a copy of a:", c)
