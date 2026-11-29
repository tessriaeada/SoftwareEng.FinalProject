"""Compare linear regression and a random forest for predicting car prices."""
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

cars = pd.read_csv("car_price_dataset_recovered.csv")
inputs = cars.drop(columns="price_usd")
price = cars["price_usd"]
train_x, test_x, train_y, test_y = train_test_split(inputs, price, test_size=0.2, random_state=42)

text_columns = ["brand", "model", "condition", "fuel_type", "transmission", "accident_history"]
prepare = ColumnTransformer([("text", OneHotEncoder(handle_unknown="ignore"), text_columns)], remainder="passthrough")

models = {
    "Linear regression": LinearRegression(),
    "Random forest": RandomForestRegressor(n_estimators=160, random_state=42, n_jobs=-1),
}
for name, model in models.items():
    pipeline = make_pipeline(prepare, model).fit(train_x, train_y)
    guesses = pipeline.predict(test_x)
    mae = mean_absolute_error(test_y, guesses)
    rmse = mean_squared_error(test_y, guesses) ** 0.5
    print(f"{name}: MAE ${mae:,.0f}  RMSE ${rmse:,.0f}  R² {r2_score(test_y, guesses):.3f}")
