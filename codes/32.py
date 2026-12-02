# Pandas DataFrame concatenation, append and merge

#a) Demonstrate concat with options and combine two CSV DataFrames
import pandas as pd

frame1 = pd.read_csv('Z:\\Semester 5\\DATA ANALYSIS LAB\\P3.csv')
frame2 = pd.read_csv('Z:\\Semester 5\\DATA ANALYSIS LAB\\p4.csv')

print(pd.concat([frame1, frame2]))
print(pd.concat([frame1, frame2], ignore_index=True))

# Demonstrate append using concat (DataFrame.append is removed in newer Pandas)
data = {
    'state': ['Ohio', 'Ohio', 'Ohio', 'Nevada', 'Nevada', 'Nevada'],
    'year': [2000, 2001, 2002, 2001, 2002, 2003],
    'pop': [1.5, 1.7, 3.6, 2.4, 2.9, 3.2]
}

frame1 = pd.DataFrame(data)
frame2 = pd.DataFrame(data)

print(pd.concat([frame2, frame1]))
print(pd.concat([frame2, frame1], ignore_index=True))

#b) Demonstrate merge on two DataFrames
import pandas as pd

df1 = pd.DataFrame({
    'employee': ['Bob', 'Jake', 'Lisa', 'Sue'],
    'group': ['Accounting', 'Engineering', 'Engineering', 'HR']
})

df2 = pd.DataFrame({
    'employee': ['Lisa', 'Bob', 'Jake', 'Sue'],
    'hire_date': [2004, 2008, 2012, 2014]
})

df3 = pd.merge(df1, df2)
print(df3)

df4 = pd.DataFrame({
    'group': ['Accounting', 'Engineering', 'HR'],
    'supervisor': ['Carly', 'Guido', 'Steve']
})

print(pd.merge(df3, df4))

df5 = pd.DataFrame({
    'group': ['Accounting', 'Accounting', 'Engineering',
              'Engineering', 'HR', 'HR'],
    'skills': ['math', 'spreadsheets', 'coding', 'linux',
               'spreadsheets', 'organization']
})

print(pd.merge(df1, df5))
