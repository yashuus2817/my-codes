# NumPy Wine Quality Dataset operations
# Keep winequality-red.csv in the specified folder.

import numpy as np

#1) Read the wine dataset, skip the header and convert to float
wines = np.genfromtxt(
    'D:\\winequality-red.csv',
    delimiter=',',
    skip_header=1,
    dtype=float
)
print(wines)

#2) Identify the shape of the array
print(wines.shape)

#3) Display the element at row 3 and column 4
print(wines[2, 3])

#4) Display the first 3 items from the 4th column
print(wines[0:3, 3])

#5) Display the 3rd column from each row
print(wines[:, 2])

#6) Display the 4th row
print(wines[3, :])

#7) Assign value 10 to the element at 2nd row and 6th column
wines[1, 5] = 10
print(wines[1, 5])

#8) Take the 10th column and assign value 666 to every element
slice_new = wines[:, 9]
print(slice_new)
slice_new[:] = 666
print("After assignment:")
print(slice_new)

#9) Display the wines array
print(wines)

#10) Find the data type and convert the array to integer
print(wines.dtype)
wines = wines.astype(int)
print(wines.dtype)

#11) Add 10 points to each quality score
p = wines[:, 11] + 10
print(p)

#12) Find the sum of all elements in the array
print(np.sum(wines))

#13) Find the sum of all values in every row
print(np.sum(wines, axis=1))

#14) Find the sum of all values in every column
print(np.sum(wines, axis=0))

#15) Add the quality column to itself
s = wines[:, -1] + wines[:, -1]
print(s)

#16) Multiply alcohol by quality
t = wines[:, -2] * wines[:, -1]
print(t)

#17) Display wines with a quality rating higher than 5
print(wines[wines[:, -1] > 5, 11:12])

#18) Check if any wines have a quality rating equal to 10
a = wines[wines[:, -1] == 10, 11:12]
print(a)

#19) Select rows where quality is over 7
print(wines[wines[:, -1] > 7, 11:12])

#20) Display wines with alcohol greater than 10 and quality greater than 7
a = wines[(wines[:, -2] > 10) & (wines[:, -1] > 7), 10:12]
print(a)

#21) Change the shape of the wines array
rows, cols = wines.shape
print(rows)
print(cols)

w = wines.reshape((cols, rows))
print(w.shape)
print("After changing the shape:")
print(w)
