# Creating and displaying Pandas DataFrames

#a) Create a DataFrame from a dictionary and display it
import pandas as pd

d = {
    'state': ['Andhra Pradesh', 'Karnataka', 'Tamilnadu', 'Kerala',
              'Delhi', 'Gujarat', 'Madhya Pradesh'],
    'year': [2000, 2000, 2000, 2000, 2000, 2000, 2000],
    'pop': [1.5, 1.7, 3.6, 2.4, 2.9, 3.2, 4.5]
}
df = pd.DataFrame(d)
print(df)

#b) Display the first five rows of a DataFrame
print(df.head())

#c) Add male population with default value 0.75 and change the index
result_frame = pd.DataFrame(
    d,
    columns=['state', 'year', 'pop', 'male population'],
    index=['a', 'b', 'c', 'd', 'e', 'f', 'g']
)
result_frame['male population'] = 0.75
print(result_frame)

#d) Create a DataFrame using nested dictionary and transpose it
d = {
    'Andhra Pradesh': {2000: 10, 2002: 12, 2020: 15},
    'Karnataka': {2002: 15, 2020: 18}
}
df1 = pd.DataFrame(d)
print(df1)
print(df1.T)

#e) Display specific columns (state and pop) of a DataFrame
d = {
    'state': ['Andhra Pradesh', 'Karnataka', 'Tamilnadu', 'Kerala',
              'Delhi', 'Gujarat', 'Madhya Pradesh'],
    'year': [2000, 2000, 2000, 2000, 2000, 2000, 2000],
    'pop': [1.5, 1.7, 3.6, 2.4, 2.9, 3.2, 4.5]
}
df2 = pd.DataFrame(d)
print(df2[['state', 'pop']])

#f) Display the first three rows of a DataFrame
print(df2.iloc[:3])
