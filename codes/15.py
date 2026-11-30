#develop the gradient descent algorithm
import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv(r"C:\Users\HP\Downloads\ML Lab Exp's\Exp-6\salary.csv")

# Display first 5 rows
print(df.head())

# Select input and output
X = df['Years_of_Experience'].values
y = df['Salary_Lakhs'].values

# Standardize data
X = (X - X.mean()) / X.std()
y = (y - y.mean()) / y.std()

# Initialize parameters
b = 0
w = 0
alpha = 0.01
n = len(X)

# Prediction
def predict(X, b, w):
    return b + w * X

# Calculate cost
def get_cost(y, y_hat):
    return np.mean((y - y_hat) ** 2)

# Update bias and weight
def update_beta(X, y, y_hat, b, w, alpha):
    db = (-2 / n) * np.sum(y - y_hat)
    dw = (-2 / n) * np.sum(X * (y - y_hat))

    b = b - alpha * db
    w = w - alpha * dw

    return b, w

# Develop Gradient Descent
y_hat = predict(X, b, w)
b, w = update_beta(X, y, y_hat, b, w, alpha)

print("Updated Bias:", b)
print("Updated Weight:", w)
print("Cost:", get_cost(y, predict(X, b, w)))

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(r"C:\Users\HP\Downloads\ML Lab Exp's\Exp-6\salary.csv")

# Select input and output
X = df['Years_of_Experience'].values
y = df['Salary_Lakhs'].values

# Standardize data
X = (X - X.mean()) / X.std()
y = (y - y.mean()) / y.std()

# Initialize parameters
b = 0
w = 0
alpha = 0.01
iterations = 1000
n = len(X)

cost = []

# Train model using Gradient Descent
for i in range(iterations):
    y_hat = b + w * X

    db = (-2 / n) * np.sum(y - y_hat)
    dw = (-2 / n) * np.sum(X * (y - y_hat))

    b = b - alpha * db
    w = w - alpha * dw

    y_hat = b + w * X
    mse = np.mean((y - y_hat) ** 2)
    cost.append(mse)

print("Final Bias:", b)
print("Final Weight:", w)
print("Final Cost:", cost[-1])

# Plot cost function
plt.plot(range(1, iterations + 1), cost)
plt.xlabel("Number of Iterations")
plt.ylabel("Cost")
plt.title("Cost Function vs Iterations")
plt.show()
