# Pandas DataFrame indexing and slicing

#a) Create a DataFrame and set Roll no as index
import pandas as pd

data = {
    'Roll no': ['Y23IT001', 'Y23IT002', 'Y22IT001', 'Y22IT002', 'Y23IT003', 'Y23IT004'],
    'Class': ['III', 'III', 'IV', 'IV', 'III', 'III'],
    'name': ['Manu', 'Nidhi', 'Lakshmi', 'Hari', 'Kamal', 'Pradhyumna'],
    'dojoining': ['15/09/2021', '25/08/2021', '15/09/2020',
                  '08/09/2020', '15/09/2021', '15/09/2021'],
    'age': [19, 19, 20, 20, 19, 19],
    'address': ['Guntur', 'Vijayawada', 'Guntur', 'Guntur', 'Hyderabad', 'Kurnool']
}
d1 = pd.DataFrame(data)
print(d1)
d2 = d1.set_index('Roll no')
print(d2)

#b) Display default index, reindex with a to h, set Roll no as index
#   and apply forward fill
import pandas as pd

data = {
    'Roll no': ['Y23IT001', 'Y23IT002', 'Y22IT001', 'Y22IT002', 'Y23IT003', 'Y23IT004'],
    'Class': ['III', 'III', 'IV', 'IV', 'III', 'III'],
    'name': ['Manu', 'Nidhi', 'Lakshmi', 'Hari', 'Kamal', 'Pradhyumna'],
    'dojoining': ['15/09/2021', '25/08/2021', '15/09/2020',
                  '08/09/2020', '15/09/2021', '15/09/2021'],
    'age': [19, 19, 20, 20, 19, 19],
    'address': ['Guntur', 'Vijayawada', 'Guntur', 'Guntur', 'Hyderabad', 'Kurnool']
}
df = pd.DataFrame(data, index=['a', 'b', 'c', 'd', 'e', 'f'])
print(df)

df2 = df.reindex(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'])
print(df2)

df3 = df.reindex(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']).ffill()
print(df3)

df4 = df.set_index('Roll no')
print(df4)

#c) Display rows 2 to 4, slice columns and display selected columns
import pandas as pd

data = {
    'Roll no': ['Y23IT001', 'Y23IT002', 'Y22IT001', 'Y22IT002', 'Y23IT003', 'Y23IT004'],
    'Class': ['III', 'III', 'IV', 'IV', 'III', 'III'],
    'name': ['Manu', 'Nidhi', 'Lakshmi', 'Hari', 'Kamal', 'Pradhyumna'],
    'dojoining': ['15/09/2021', '25/08/2021', '15/09/2020',
                  '08/09/2020', '15/09/2021', '15/09/2021'],
    'age': [19, 19, 20, 20, 19, 19],
    'address': ['Guntur', 'Vijayawada', 'Guntur', 'Guntur', 'Hyderabad', 'Kurnool']
}
df = pd.DataFrame(data)
print(df)

print(df.loc[2:4, ['Roll no']])
print(df.loc[2:4])
print(df.loc[:, ['name', 'address']])
print(df.iloc[2])
print(df.loc[3, ['name', 'address', 'Roll no']])

#d) Display selected rows, selected columns, filtered students and alternate rows
import pandas as pd

data = {
    'Roll no': ['Y23IT001', 'Y23IT002', 'Y22IT001', 'Y22IT002', 'Y23IT003', 'Y23IT004'],
    'Class': ['III', 'III', 'IV', 'IV', 'III', 'III'],
    'name': ['Manu', 'Nidhi', 'Lakshmi', 'Hari', 'Kamal', 'Pradhyumna'],
    'dojoining': ['15/09/2021', '25/08/2021', '15/09/2020',
                  '08/09/2020', '15/09/2021', '15/09/2021'],
    'age': [19, 19, 20, 20, 19, 19],
    'address': ['Guntur', 'Vijayawada', 'Guntur', 'Guntur', 'Hyderabad', 'Kurnool']
}
df = pd.DataFrame(data)
print(df)

print(df.iloc[[2, 4], :])
print(df.loc[3, ['name', 'address', 'Roll no']])
print(df.loc[(df['Class'] == 'III') & (df['address'] == 'Guntur')])
print(df.iloc[[True, False, True, False, True, False]])

#e) Create two DataFrames and perform arithmetic operations
import pandas as pd

df1 = pd.DataFrame([1, 2, 3, 4, 5])
df2 = pd.DataFrame([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])

print(df1 + df2)
print(df1 - df2)
print(df1 * df2)
print(df1 / df2)

#f) Create temperature and humidity DataFrames and calculate statistics
import numpy as np
import pandas as pd

index = ['D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8', 'D9', 'D10']

gnt = pd.DataFrame({
    'temperature': [12, -2, 4, 7, 8, 6, 3, 2, 9, -3],
    'humidity': [12, -9, 0, 4, 5, 6, 3, 2, -3, 8]
}, index=index)

vijayawada = pd.DataFrame({
    'temperature': [10, -3, 4, 7, 8, 9, 3, 2, 1, 5],
    'humidity': [8, -9, -2, 4, 5, 1, 8, 5, 3, 7]
}, index=index)

f = lambda x: x.max() - x.min()

print("Guntur:")
print("Absolute values:")
print(gnt.abs())
print("Average:")
print(gnt.mean())
print("Minimum:")
print(gnt.min())
print("Maximum:")
print(gnt.max())
print("Maximum - Minimum:")
print(gnt.apply(f))
print("Descending index order:")
print(gnt.sort_index(ascending=False))

print("Vijayawada:")
print("Absolute values:")
print(vijayawada.abs())
print("Average:")
print(vijayawada.mean())
print("Minimum:")
print(vijayawada.min())
print("Maximum:")
print(vijayawada.max())
print("Maximum - Minimum:")
print(vijayawada.apply(f))
print("Descending index order:")
print(vijayawada.sort_index(ascending=False))
