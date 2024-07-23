import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.metrics import r2_score, mean_squared_error, PredictionErrorDisplay
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler

file = input("What file would you like to use? ")

df = pd.read_csv(file)

X = df[['TIME-TO-EXPIRATION','STRIKE-PRICE']]
y = df['IV']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2)

scaler = StandardScaler()
scaler.fit(X_train)
X_train = scaler.transform(X_train)
X_test = scaler.transform(X_test)

param_grid = {
    'hidden_layer_sizes': [(50,), (100,), (150,)],  # Try different sizes of hidden layers
    'activation': ['relu', 'tanh'],  # Activation functions to try
    'alpha': [0.0001, 0.001, 0.01],  # Regularization parameter
    'max_iter': [1000, 1500, 2000]  # Maximum number of iterations
}

mlp = MLPRegressor(random_state=42)

grid_search = GridSearchCV(estimator=mlp, param_grid=param_grid, cv=3, scoring='r2', verbose=1, n_jobs=-1)

grid_search.fit(X_train, y_train)

best_model = grid_search.best_estimator_

y_pred = best_model.predict(X_test)

# Calculate R-squared score
r2 = r2_score(y_test, y_pred)
print(f'R-squared: {r2:.2f}')

# Calculate Mean Squared Error (MSE)
mse = mean_squared_error(y_test, y_pred)
print(f'Mean Squared Error (MSE): {mse:.2f}')



# Plotting the prediction errors


