import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error, PredictionErrorDisplay, mean_absolute_error

file = '../../iv/IXIC_iv_cleaned.csv'

df = pd.read_csv(file)

X = df[['TIME-TO-EXPIRATION', 'STRIKE-PRICE', 'IV', 'ADJ CLOSE', 'OPEN-INTEREST']]
y = df[['MARK-PRICE']]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2)

rf = RandomForestRegressor(random_state=42)

param_grid = {
    'n_estimators': [10, 50, 100, 200],          
    'max_depth': [None, 10, 20, 30],             
    'min_samples_split': [2, 5, 10],             
    'min_samples_leaf': [1, 2, 4],                
    'bootstrap': [True, False]                    
}

grid_search = GridSearchCV(estimator=rf, param_grid=param_grid, 
                           cv=5, scoring='neg_mean_squared_error', 
                           n_jobs=-1, verbose=2)

grid_search.fit(X_train, y_train)


best_rf = grid_search.best_estimator_
y_pred = best_rf.predict(X_test)

mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print(f'Mean Squared Error (MSE): {mse:.2f}')
print(f'R-squared: {r2:.2f}')

mea = mean_absolute_error(y_test, y_pred)
print(f'Mean Absolute Error (MEA): {mea:.2f}')

disp = PredictionErrorDisplay.from_estimator(best_rf, X, y)
plt.savefig('forest_price_plot.png')