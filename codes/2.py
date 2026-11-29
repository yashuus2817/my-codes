import pandas as pd
import numpy as np
import statsmodels.api as sm
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import seaborn as sn

data = {
    'Study Hours': [1, 2, 3, 4],
    'Scores': [40, 50, 60, 70]
}

df = pd.DataFrame(data)

X = sm.add_constant(df[['Study Hours']])
y = df['Scores']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=100
)

lm = sm.OLS(y_train, X_train).fit()

prediction = lm.predict(pd.DataFrame({
    'const': [1],
    'Study Hours': [3.5]
}))

print("Predicted Score:", prediction.iloc[0])

predicted = lm.predict(X)

plt.figure(figsize=(6, 4))
plt.scatter(
    df['Study Hours'], df['Scores'],
    color='blue', s=80, label='Data Points'
)
plt.plot(
    df['Study Hours'], predicted,
    color='red', label='Regression Line'
)

plt.title("Simple Linear Regression")
plt.xlabel("Study Hours")
plt.ylabel("Scores")
plt.show()

import pandas as pd
import numpy as np
import statsmodels.api as sm
from sklearn.model_selection import train_test_split
df=pd.read_csv(r"C:\Users\HP\Downloads\ML Lab Exp's\Exp-2\MBA Salary.csv")
X=sm.add_constant(df['Percentage in Grade 10'])
y=df['Salary']
train_X,test_X,train_y,test_y=train_test_split(X,y,test_size=0.8,random_state=100)
lm=sm.OLS(train_y,train_X).fit()
print(lm.params)
new_data=pd.DataFrame({
    'const':[1],
    'Percentage in Grade 10':[60]
})
prediction=lm.predict(new_data)
print(prediction)

from sklearn.metrics import r2_score
prediction=lm.predict(train_X)
r2=r2_score(train_y,prediction)
print("R sqaured value:",r2)

import matplotlib.pyplot as plt
import seaborn as sn
import statsmodels.api as sm
from scipy import stats
import numpy as np
%matplotlib inline

salary_resid = lm.resid

# Standardize residuals
salary_resid = (salary_resid - salary_resid.mean()) / salary_resid.std(ddof=1)

# Create P-P plot
probplot = sm.ProbPlot(salary_resid)

plt.figure(figsize=(6,4))
probplot.ppplot(line='45')

plt.title("P-P Plot")
plt.xlabel("Theoretical probabilities")
plt.ylabel("Sample probabilities")
plt.show()

def get_standardized_values(vals):
    return (vals-vals.mean())/vals.std()
plt.scatter(get_standardized_values(lm.fittedvalues),get_standardized_values(salary_resid))
plt.title("Residual plot")
plt.xlabel("Standardized predicted values")
plt.ylabel("Standardized Residuals")
plt.show()

from scipy.stats import zscore
df['zscore']=zscore(df.Salary)
df[(df.zscore>3.0)|(df.zscore< -3.0)]
print(df.zscore)

import numpy as np
import matplotlib.pyplot as plt
influence=lm.get_influence()
(c,p)=influence.cooks_distance
plt.stem(
    np.arange(len(c)),
    np.round(c,3),
    markerfmt=",")
plt.title("Cooks distance")
plt.xlabel("Raw index")
plt.ylabel("Cook's distance")
plt.show()

from statsmodels.graphics.regressionplots import influence_plot
fig,ax=plt.subplots(figsize=(8,6))
influence_plot(lm,ax=ax)
plt.title("Leverage values")
plt.xlabel("H Leverage")
plt.ylabel("Standardized residuals")
plt.show()

#Prediction
prediction=lm.predict([(1,60)])
print("prediction:",prediction)
y_pred=lm.predict(test_X)
#Accuracy
from sklearn.metrics import mean_absolute_error,mean_squared_error
from sklearn.metrics import r2_score
r2=r2_score(test_y,y_pred)
mae=mean_absolute_error(test_y,y_pred)
rmse=np.sqrt(mean_squared_error(test_y,y_pred))
print("R2 Score:",round(r2,3))
print("MAE:",round(mae,2))
print("RMSE:",round(rmse,2))
