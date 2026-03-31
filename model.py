# Machine learning model module
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import pandas as pd
import numpy as np

df = pd.read_csv("data/5year_all_india_mandi_data.csv")

# Example simple model - Predict modal_price
df = df.dropna(subset=['min_price', 'max_price', 'modal_price'])

X = df[['min_price', 'max_price']]
y = df['modal_price']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
accuracy = r2_score(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print("Model R² Score:", accuracy)
print("Model RMSE:", rmse)
