# Pandas Series Operations

#a) Create and display a one-dimensional Series
import pandas as pd

l = []
n = int(input("Enter the number of elements: "))
for i in range(n):
    ele = int(input("Enter element: "))
    l.append(ele)

ds = pd.Series(l)
print(ds)

#b) Convert a Pandas Series to Python list and display its type
print(type(ds))
l1 = ds.tolist()
print(l1)
print(type(l1))

#c) Add, subtract, multiply and divide two Pandas Series
import pandas as pd

l1 = []
n = int(input("Enter the number of elements: "))
for i in range(n):
    l1.append(int(input("Enter element: ")))
ds1 = pd.Series(l1)

l2 = []
n = int(input("Enter the number of elements: "))
for i in range(n):
    l2.append(int(input("Enter element: ")))
ds2 = pd.Series(l2)

print("Addition:")
print(ds1 + ds2)
print("Subtraction:")
print(ds1 - ds2)
print("Multiplication:")
print(ds1 * ds2)
print("Division:")
print(ds1 / ds2)

#d) Compare the elements of two Pandas Series
print(ds1 == ds2)

#e) Convert a dictionary to a Pandas Series
import pandas as pd

d1 = {'y23it001': 'A', 'y23it002': 'B', 'y23it003': 'C'}
new_series = pd.Series(d1)
print(new_series)

#f) Convert a NumPy array to a Pandas Series
import numpy as np
import pandas as pd

l = []
n = int(input("Enter the number of elements: "))
for i in range(n):
    l.append(int(input("Enter element: ")))

a = np.array(l)
series = pd.Series(a)
print(series)

#g) Sort a given Series
import pandas as pd

l = []
n = int(input("Enter the number of elements: "))
for i in range(n):
    l.append(int(input("Enter element: ")))

ds = pd.Series(l)
print(ds.sort_values())

#h) Create a subset of a Series based on a condition (elements equal to 6)
print(ds[ds == 6])

#i) Change the order of index of a Series
import pandas as pd

s = pd.Series([1, 2, 3, 4, 5], index=['A', 'B', 'C', 'D', 'E'])
print(s)
s = s.reindex(index=['B', 'A', 'D', 'C', 'E'])
print(s)

#j) Get items of a Series not present in another Series
import pandas as pd

sr1 = pd.Series([20, 14, 56, 55, 76, 88])
sr2 = pd.Series([22, 44, 55, 76, 88])
result = sr1[~sr1.isin(sr2)]
print(result)

#k) Convert first and last characters of each word to uppercase
#   and calculate the number of characters in each word
import pandas as pd

series1 = pd.Series(['php', 'python', 'java', 'c#'])
result = series1.map(lambda x: x[0].upper() + x[1:-1] + x[-1].upper())
print(result)

result = series1.map(lambda x: len(x))
print(result)
