# Missing values, CSV files and Excel files

#a) Demonstrate filling and removing missing values in a numeric DataFrame
import numpy as np
import pandas as pd

frame1 = pd.DataFrame([
    [1, np.nan, 3, None, 4],
    [None, 1, np.nan, 4, 7],
    [2, 3, 4, 5, 6]
])

print(frame1.dropna())
print(frame1.dropna(axis='columns'))
print(frame1.dropna(axis='rows'))
print(frame1.fillna(0))
print(frame1.ffill())
print(frame1.bfill())

#b) Read and display data from CSV and Excel files
import pandas as pd

df = pd.read_csv('D:\\p1.csv')
df1 = pd.read_excel('D:\\p2.xls')

print(df)
print(df1)
print(df.head())
print(df1.head())
print(df.head(10))
print(df1.head(10))

df = pd.read_csv('D:\\p1.csv', nrows=10)
print(df)

#c) Read student marks from CSV, handle missing values and calculate totals
import pandas as pd

df_student = pd.read_csv('D:\\student.csv')

print(df_student)

df_zero = df_student.fillna(0)
print(df_zero)
print(df_zero.sum(axis=1))

df_backward = df_student.bfill()
print(df_backward)
print(df_backward.sum(axis=1))

df_forward = df_student.ffill()
print(df_forward)
print(df_forward.sum(axis=1))
