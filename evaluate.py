from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split

import joblib
import matplotlib.pyplot as plt
import pandas as pd
import train

try:
    model = joblib.load("model.pkl")
    scaler = joblib.load("scaler.pkl")
except FileNotFoundError:
    train.train_model()
    exit()

# Testing
def evaluate():

    # Load and Split the Data
    df = pd.read_csv("trainingdata.csv")
    X = df[["size", "rooms"]].to_numpy()
    y = df["price"].to_numpy().ravel()
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Feature Scaling
    X_test_scaled = scaler.transform(X_test)
    
    y_pred = model.predict(X_test_scaled)
    print("Model Accuracy (R²):", r2_score(y_test, y_pred))
    plt.scatter(y_test, y_pred, alpha=0.6)

    min_val = min(y_test.min(), y_pred.min())
    max_val = max(y_test.max(), y_pred.max())

    plt.plot([min_val, max_val], [min_val, max_val], color="red")

    plt.xlabel("Actual Price")
    plt.ylabel("Predicted Price")
    plt.title("Actual vs Predicted")
    plt.show()