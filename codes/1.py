#exp-1
import pandas as pd
df=pd.read_csv(r"C:\Users\HP\Downloads\ML Lab Exp's\Exp-1\student_performance_100_samples.csv")
df.head(5)

df.tail(3)

#display shape,column names,datatypes,memory usage
df.shape

df.columns

df.dtypes

df.memory_usage

#display all students belong to CSE
df[df['Department']=='CSE']

#display female students
df[df['Gender']=='F']

#display 2 to 8 rows
df[2:9]

#display only name & CGPA columns
df[['Name','CGPA']]

#display distribution of students among dept's
df['Department'].value_counts()

#display male & female students
df['Gender'].value_counts()

#display no.of students in CSE
CSE=(df['Department']=='CSE').sum()
print(CSE)

#display percentage distribution of depts
df['Department'].value_counts(normalize=True)*100

#Analyze gender distribution across departments and plot it
import matplotlib.pyplot as plt
gender_distr=pd.crosstab(df['Department'],df['Gender'])
print(gender_distr)
gender_distr.plot(kind='bar',figsize=(10,8))
plt.xlabel('gender_distr')
plt.ylabel('Department')
plt.title('gender distribution')
plt.xticks(rotation=0)
plt.show()

#rank students according to performance
top3=df.sort_values(by='CGPA',ascending=False).head(3)
print(top3)
bottom2=df.sort_values(by='CGPA',ascending=False).tail(2)
print(bottom2)
attendance=df.sort_values(by='Attendance',ascending=False)[['Name','Department']]
print(attendance)

#performance metrics
df['Total_Marks']=df['Mid1']+df['Mid2']
print(df['Total_Marks'])
df['Average Marks']=df[['Mid1','Mid2']].mean()
print(df['Average Marks'])
grades=[]
for i in range(len(df)):
    avg=df['Total_Marks'][1]
    if avg>=90:
        grades.append('A+')
    elif avg>=80:
        grades.append('A')
    elif avg>=70:
        grades.append('B')
    elif avg>=60:
        grades.append('C')
    elif avg>=50:
        grades.append('D')
    else:
        grades.append('F')
df['Grade']=grades
print(df[['Name','Grade']])
scholarship=[]
for i in range(len(df)):
    cgpa=df['CGPA'].iloc[i]
    if cgpa>=9:
        scholarship.append('Eligible')
    else:
        scholarship.append('Not eligible')
df['Scholarship']=scholarship
print(df[['Name','Scholarship']])

#analyze dept wise performance
department_analysis=df.groupby('Department')[['Total_Marks','Average Marks','CGPA']].mean()
department_analysis=department_analysis.round(2)
print(department_analysis)

import pandas as pd

# Academic data
academic_data = {
    'student_ID': ['S101', 'S102', 'S103', 'S104', 'S105'],
    'CGPA': [8.5, 9.2, 7.8, 8.9, 9.5]
}

df = pd.DataFrame(academic_data)

# Placement data
placement_data = {
    'student_ID': ['S101', 'S102', 'S103', 'S104', 'S105'],
    'Company': ['Google', 'Amazon', 'Wipro', 'Infosys', 'TCS'],
    'Package': [24.5, 43.0, 34.5, 23.0, 45.0]
}

placement_df = pd.DataFrame(placement_data)

# Left Join
left_join_df = pd.merge(df, placement_df, on='student_ID', how='left')
print("LEFT JOIN:")
print(left_join_df)

# Right Join
right_join_df = pd.merge(df, placement_df, on='student_ID', how='right')
print("\nRIGHT JOIN:")
print(right_join_df)

# Full Outer Join
full_outer_join_df = pd.merge(df, placement_df, on='student_ID', how='outer')
print("\nFULL OUTER JOIN:")
print(full_outer_join_df)

import pandas as pd
df=pd.read_csv(r"C:\Users\HP\Downloads\ML Lab Exp's\Exp-1\student_performance_100_samples.csv")
df.head(5)

#normalize marks data and identify high performing students
df['Average_Marks']=df[['Mid1','Mid2','Project']].mean(axis=1)
df['Normalized_Marks']=(
    (df['Average_Marks']-df['Average_Marks'].min())/
    (df['Average_Marks'].max()-df['Average_Marks'].min()))
print(df['Normalized_Marks'])
high=df[df['Average_Marks']>=80]
print(high)

#modify dataframe structure by renaming age and project columns and reset index after deletion
df_modified=df.drop(columns=['Age','Project'])
df_modified=df_modified.reset_index(drop=True)
print(df_modified.head())

import pandas as pd
df=pd.read_csv(r"C:\Users\HP\Downloads\ML Lab Exp's\Exp-1\student_performance_100_samples.csv")
eligible=df[
    (df['Attendance']>=85)&
    (df['CGPA']>=8.0)&
    (df['Project']>=80)]
eligible.to_csv('eligible_students.csv',index='False')
print(f"eligible students:{len(eligible)}")
