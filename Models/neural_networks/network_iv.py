import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.metrics import r2_score, mean_squared_error, PredictionErrorDisplay, mean_absolute_error
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler

file = '../../iv/IXIC_iv_cleaned.csv'

df = pd.read_csv(file)

X = df[['TIME-TO-EXPIRATION','STRIKE-PRICE', 'MARK-PRICE', 'ADJ CLOSE', 'OPEN-INTEREST']]
y = df['IV']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2)

scaler = StandardScaler()
scaler.fit(X_train)
X_train = scaler.transform(X_train)
X_test = scaler.transform(X_test)

param_grid = {
    'hidden_layer_sizes': [(50,), (100,), (150,)],  
    'activation': ['relu', 'tanh'],  
    'alpha': [0.0001, 0.001, 0.01],  
    'max_iter': [1000, 1500, 2000]  
}

mlp = MLPRegressor(random_state=42)

grid_search = GridSearchCV(estimator=mlp, param_grid=param_grid, cv=3, scoring='r2', verbose=1, n_jobs=-1)

grid_search.fit(X_train, y_train)

best_model = grid_search.best_estimator_

y_pred = best_model.predict(X_test)

r2 = r2_score(y_test, y_pred)
print(f'R-squared: {r2:.2f}')

mse = mean_squared_error(y_test, y_pred)
print(f'Mean Squared Error (MSE): {mse:.2f}')

mea = mean_absolute_error(y_test, y_pred)
print(f'Mean Absolute Error (MEA): {mea:.2f}')

disp = PredictionErrorDisplay.from_estimator(best_model, X, y)
plt.savefig('network_iv_plot.png')

