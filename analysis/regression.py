# Using Linear Regression for data analysis

from pathlib import Path

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

file_path = Path(__file__).resolve().parents[1] / "data" / "fares.csv"
data = pd.read_csv(file_path, delimiter=';')

# Select numeric columns only (so we could disclude "Point Label" column)
numeric_data = data.select_dtypes(include='number')

# Separate features (X) and target (y)
X = numeric_data.drop(columns=['Price', 'Class Type' , 'Other variables that are deemed unimportant for the model'])
y = numeric_data['Price']
# "Class Type" is dropped because models are calculated separately for each class group

# Initialize and fit the linear regression model
model = LinearRegression()
model.fit(X, y)

# Extract coefficients and intercept
coefficients = model.coef_
intercept = model.intercept_

# Results:
r2 = model.score(X, y)
print("Coefficients:", coefficients)
print("Intercept:", intercept)
print("Model Accuracy (R^2):", r2)
