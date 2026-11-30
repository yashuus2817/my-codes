import pandas as pd
import numpy as np
import statsmodels.api as sm
from sklearn.model_selection import train_test_split

df = pd.read_csv(r"C:\Users\HP\Downloads\ML Lab Exp's\Exp-3\IPL IMB381IPL2013.csv")

X_features = [
    'AGE', 'COUNTRY', 'PLAYING ROLE', 'T-RUNS', 'WKTS',
    'ODI-RUNS-S', 'ODI-SR-B', 'ODI-WKTS', 'ODI-SR-BL',
    'CAPTAINCY EXP', 'RUNS-S', 'HS', 'AVE', 'SR-B',
    'SIXERS', 'RUNS-C', 'AVE-BL', 'ECON', 'SR-BL'
]

categorical_features = [
    'AGE', 'COUNTRY', 'PLAYING ROLE', 'CAPTAINCY EXP'
]

encoded_df = pd.get_dummies(
    df[X_features],
    columns=categorical_features,
    drop_first=True,
    dtype=int
)

X = sm.add_constant(encoded_df)
y = df['SOLD PRICE']

train_X, test_X, train_y, test_y = train_test_split(
    X, y, test_size=0.8, random_state=42
)

# Build the MLR model on the training dataset
model = sm.OLS(train_y, train_X).fit()

print(model.summary())

from statsmodels.stats.outliers_influence import variance_inflation_factor
import pandas as pd
def get_vif_factors(X):
    vif=[
        variance_inflation_factor(X.values,i)
        for i in range(X.shape[1])
    ]
    vif_factors=pd.DataFrame()
    vif_factors['column']=X.columns
    vif_factors['VIF']=vif
    return vif_factors
vif_factors=get_vif_factors(encoded_df)
vif_factors

high_vif_df=vif_factors[vif_factors['VIF']>4].sort_values("VIF",ascending=False)
print(high_vif_df)
large_vif_features=high_vif_df['column'].tolist()
#mapping
import matplotlib.pyplot as plt
import seaborn as sn
plt.figure(figsize=(10,8))
sn.heatmap(train_X[large_vif_features].corr(),
           annot=True,
           cmap='YlGnBu',
           fmt=".2f")
plt.title("Correlation heatmap")
plt.show()

print(df.columns.tolist())

columns_to_be_removed=['T-RUNS','T-WKTS','RUNS-S','HS','AVE','RUNS-C','SR-B','AVE-BL','ECON','ODI-SR-B','ODI-RUNS-S','AGE_2','SR-BL']
X_new_features=[
    col for col in encoded_df.columns
    if col not in columns_to_be_removed]
print(get_vif_factors(encoded_df[X_new_features]))
train_X_new=train_X.drop(
    columns=columns_to_be_removed,
    errors='ignore')
train_X_new=sm.add_constant(train_X_new,has_constant='add')
ipl_model_2=sm.OLS(train_y,train_X_new).fit()
ipl_model_2.summary()

from statsmodels.graphics.gofplots import ProbPlot
import matplotlib.pyplot as plt

resid = ipl_model_2.resid
probplot = ProbPlot(resid)

plt.figure(figsize=(8, 6))
probplot.ppplot(line='45')
plt.title("P-P Plot")
plt.xlabel("Theoretical probabilities")
plt.ylabel("Sample probabilities")
plt.show()

import numpy as np
import matplotlib.pyplot as plt
from statsmodels.graphics.regressionplots import influence_plot

# 1. Residual plot for homoscedasticity and model specification
def get_standardized_values(vals):
    return (vals - vals.mean()) / vals.std()

resid = ipl_model_2.resid

plt.figure(figsize=(8, 6))
plt.scatter(
    get_standardized_values(ipl_model_2.fittedvalues),
    get_standardized_values(resid)
)
plt.axhline(y=0, color='red', linestyle='--')
plt.title("Residual Plot")
plt.xlabel("Standardized predicted values")
plt.ylabel("Standardized residuals")
plt.show()

print("Observations:", ipl_model_2.nobs)
print("Parameters:", ipl_model_2.params.shape)
print("Leverage values:", ipl_model_2.get_influence().hat_matrix_diag[:10])
print("Residuals:", ipl_model_2.resid.head(10))

        
import statsmodels.api as sm
from sklearn.model_selection import train_test_split

# Use fewer predictors to avoid overfitting
simple_features = ['T-RUNS', 'ODI-RUNS-S', 'RUNS-S', 'SIXERS', 'WKTS']

X_simple = df[simple_features].apply(
    lambda col: __import__('pandas').to_numeric(col, errors='coerce')
)
y_simple = __import__('pandas').to_numeric(df['SOLD PRICE'], errors='coerce')

data = X_simple.join(y_simple.rename('SOLD PRICE')).dropna()
X_simple = sm.add_constant(data[simple_features])
y_simple = data['SOLD PRICE']

train_X_new, test_X_new, train_y, test_y = train_test_split(
    X_simple, y_simple, test_size=0.2, random_state=42
)

ipl_model_2 = sm.OLS(train_y, train_X_new).fit()
print(ipl_model_2.summary())

import matplotlib.pyplot as plt
from statsmodels.graphics.regressionplots import influence_plot

k = train_X_new.shape[1] - 1
n = train_X_new.shape[0]

print("No. of variables:", k)
print("No. of observations:", n)
print("Leverage cutoff:", round(3 * (k + 1) / n, 3))

fig, ax = plt.subplots(figsize=(8, 6))
influence_plot(ipl_model_2, ax=ax)

ax.set_title("Leverage Values")
ax.set_xlabel("H-Leverage")
ax.set_ylabel("Standardized Residuals")

plt.tight_layout()
plt.show()

import numpy as np
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

# Predict using the reduced model
pred_y = ipl_model_2.predict(test_X_new)

# Calculate evaluation metrics
r2 = r2_score(test_y, pred_y)
mae = mean_absolute_error(test_y, pred_y)
rmse = np.sqrt(mean_squared_error(test_y, pred_y))

print("R squared error:", round(r2, 4))
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))

import pandas as pd
import numpy as np
import statsmodels.api as sm
import matplotlib.pyplot as plt
import seaborn as sn
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score,mean_squared_error,mean_absolute_error
from statsmodels.stats.outliers_influence import variance_inflation_factor
from statsmodels.graphics.regressionplots import influence_plot
from statsmodels.graphics.gofplots import ProbPlot
from scipy import stats

#Build the model
df=pd.read_csv(r"C:\Users\HP\Downloads\ML Lab Exp's\Exp-3\house_price_mlr_100_samples.csv")
X_features=['Area','Bedrooms','BuiltUp','Age']
X=sm.add_constant(df[X_features])
y=df['Price']
train_X,test_X,train_y,test_y=train_test_split(X,y,test_size=0.8,random_state=42)
model=sm.OLS(train_y,train_X).fit()

#correlation matrix
corr_matrix=df[X_features].corr()
print(corr_matrix.round(3))
plt.figure(figsize=(6,5))
sn.heatmap(corr_matrix,annot=True,cmap='YlGnBu',fmt='.2f',square=True)
plt.title("Correlation matrix")
plt.show()

#detect multicollinearity
def get_vif_factors(X):
    X_matrix=X.to_numpy()
    vif=[
        variance_inflation_factor(X_matrix,i)
        for i in range(X_matrix.shape[1])]
    return pd.DataFrame({
        'Columns':X.columns,
        'VIF':vif})
vif_factors=get_vif_factors(X[X_features])
print(vif_factors.sort_values('VIF',ascending=False))
large_vif_factors=vif_factors[vif_factors['VIF']>4]['Columns'].tolist()
X_new_features=[f for f in X_features if f not in ['BuiltUp']]
train_X=train_X[['const']+X_new_features]
test_X=test_X[['const']+X_new_features]
model_2=sm.OLS(train_y,train_X).fit()
print(model_2.summary())

#regression performance metrics
pred_y=model_2.predict(test_X)
print("prediction:",pred_y)
r_squared=r2_score(test_y,pred_y)
mae=mean_absolute_error(test_y,pred_y)
rmse=np.sqrt(mean_squared_error(test_y,pred_y))
print("R-squared:",r2_score)
print("MAE:",mae)
print("RMSE:",rmse)

#Residual analysis visualization
#p-p plot
resid=model_2.resid
probplot=ProbPlot(resid)
plt.figure(figsize=(10,8))
probplot.ppplot(line="45")
plt.title("p-p plot")
plt.xlabel("Theoritical probabilities")
plt.ylabel("Sample probabilities")
plt.show()

#test of homoscedasticity
def get_standardized_values(vals):
    return (vals-vals.mean())/vals.std()
plt.figure(figsize=(10,8))
plt.scatter(get_standardized_values(model_2.fittedvalues),get_standardized_values(resid))
plt.title("Residual plot")
plt.xlabel("Standardized predicted values")
plt.ylabel("Standardized residuals")
plt.show()
