import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error, PredictionErrorDisplay
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.ensemble import GradientBoostingRegressor

file = '../../iv/RUT/RUT_iv.csv'

df = pd.read_csv(file)

X = df[['TIME-TO-EXPIRATION', 'STRIKE-PRICE', 'IV', 'OPEN-INTEREST', 'ADJ CLOSE']]
y = df['MARK-PRICE']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2)

param_grid = {
    'n_estimators':[100, 200, 300],
    'learning_rate':[0.01, 0.1, 0.2],
    'max_depth':[3, 4, 5],
    'min_samples_split':[2, 5, 10],
    'min_samples_leaf':[1, 2, 4],
    'subsample':[0.8, 0.9, 1.0],
    'criterion':['friedman_mse']
}

gbr = GradientBoostingRegressor(random_state=42)

grid_search = GridSearchCV(estimator=gbr, param_grid=param_grid, cv=5, scoring='neg_mean_squared_error', verbose=2, n_jobs=-1)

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
plt.savefig('gradient_iv_price.png')