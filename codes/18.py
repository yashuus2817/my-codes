import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA

# Load dataset
df = pd.read_csv(r"C:\Users\HP\Downloads\ML Lab Exp's\Exp-9\store.csv")

# Convert Date column and sort data
df['Date'] = pd.to_datetime(df['Date'])
df = df.sort_values('Date')
df.set_index('Date', inplace=True)

# Select time series
y = df['demand']

# Build ARIMA model
model = ARIMA(y, order=(1, 1, 1))
model_fit = model.fit()

# Forecast next 10 values
forecast = model_fit.forecast(steps=10)

# Display forecasted values
print("Forecasted Demand:")
print(forecast)

# Plot actual and forecasted values
plt.figure(figsize=(10, 5))
plt.plot(y, label='Actual Demand')
plt.plot(forecast, label='Forecasted Demand', color='red')
plt.xlabel('Date')
plt.ylabel('Demand')
plt.title('ARIMA Demand Forecasting')
plt.legend()
plt.show()

# Display model parameters
print("ARIMA Model Parameters:")
print(model_fit.params)

# Display evaluation parameters
print("Log Likelihood:", model_fit.llf)
print("AIC:", model_fit.aic)
print("BIC:", model_fit.bic)
