# NumPy array indexing and slicing
import numpy as np

a = np.array([0, 1, 2, 13, 4, 95, 6, 57, 8])
print("Original elements:", a)

ind = a[[1, 2, 5, 7]]
print("Indexed elements:", ind)

s = a[3:6]
print("Slicing elements from 3:6:", s)

ss = a[-4:-1]
print(ss)
ss.sort()
print("After slicing and sorting:", ss)

b = np.array([[1, 22, 34], [45, 31, 29], [62, 12, 71]])
sli = b[:3, 1:]
print("2D array sliced elements:", sli)

arr_bool = np.array([1, 2, 3, 4, 5, 6, 7, 8])
arr_bool[arr_bool % 2 == 0] = 0
print("Boolean indexed elements:", arr_bool)

arr_fancy = np.array([100, 200, 300, 400, 500, 600])
arr_fancy[np.array([0, 3, 4])] = np.array([333, 666, 999])
print("Fancy indexed values:", arr_fancy)
