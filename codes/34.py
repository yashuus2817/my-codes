# Iris Dataset Operations
# Keep iris.csv in the same folder as this Python program,
# or change the file path below.

#1) Print the Iris dataset
import numpy as np
import pandas as pd

df = pd.read_csv('D:\\iris.csv')
print(df)

#2) Print the structure of the Iris dataset
df.info()

#3) Print the summary of all variables
print(df.describe())

#4) Count the number of columns
print(df.shape[1])

#5) Count the number of rows
print(df.shape[0])

#6) Display a logical vector indicating duplicate rows
print(df.duplicated())

#7) Extract duplicate rows
print(df[df.duplicated()])

#8) Extract unique species
print(df['species'].unique())

#9) Print the indices of duplicate rows
print(df[df.duplicated()].index)

#10) Print the first five and last five rows
print(df.head())
print(df.tail())

#11) Count unique (non-duplicate) rows
print((~df.duplicated()).sum())

#12) Count duplicate rows
print(df.duplicated().sum())

#13) Sort the dataset in ascending order of sepal length
print(df.sort_values(by='sepal length in cm', ascending=True))

#14) Check whether missing values are present
print(df.isnull())

#15) Display the number of missing values in each column
print(df.isnull().sum())

#16) Replace all missing values with zero
print(df.fillna(0))

#17) Calculate mean, median, standard deviation and variance
#    of petal width for Iris-setosa
import statistics
import math

iris = df[df['species'] == 'Iris-setosa']
petal_width = iris['petal width in cm']

print(petal_width.mean())
print(petal_width.median())
print(statistics.variance(petal_width))
print(math.sqrt(statistics.variance(petal_width)))

#18) Print rows from 10th to 20th
print(df.iloc[9:20])

#19) Print species, petal length and petal width
iris = df[['species', 'petal length in cm', 'petal width in cm']]
print(iris)

#20) Display records only with species Iris-setosa
print(df[df['species'] == 'Iris-setosa'])

#21) Count the number of times each species occurs
print(df['species'].value_counts())

#22) Find minimum and maximum sepal width
print(df['sepal width in cm'].min())
print(df['sepal width in cm'].max())

#23) Add a new column containing the sum of the first four columns
cols = df.columns[0:4]
df['sum'] = df[cols].sum(axis=1)
print(df)
