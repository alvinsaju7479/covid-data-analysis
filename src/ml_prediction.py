from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
import matplotlib.pyplot as plt
import pandas as pd

def train_prediction_model(df):

    daily = df.groupby('Date').sum(numeric_only=True)

    daily = daily.reset_index()

    # Create numerical feature
    daily['Days'] = range(len(daily))

    X = daily[['Days']]
    y = daily['Confirmed']

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = LinearRegression()

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)

    print(f"Mean Absolute Error: {mae}")

    # Predict future
    future_day = [[len(daily) + 30]]

    future_prediction = model.predict(future_day)

    print(f"Predicted cases after 30 days: {future_prediction[0]:.0f}")

    # Visualization
    plt.figure(figsize=(10,5))

    plt.scatter(
        X_test,
        y_test,
        label='Actual'
    )

    plt.plot(
        X_test,
        predictions,
        label='Predicted'
    )

    plt.title("ML Prediction Model")

    plt.xlabel("Days")

    plt.ylabel("Confirmed Cases")

    plt.legend()

    plt.tight_layout()

    plt.savefig("images/ml_prediction.png")

    print("ML prediction graph saved!")