from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

import pandas as pd
import joblib

def train_model():
    model = LinearRegression()

    # Load and Split the Data
    df = pd.read_csv("trainingdata.csv")
    X = df[["size", "rooms"]].to_numpy()
    y = df["price"].to_numpy().ravel()
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Feature Scaling and Training
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train) 

    # Training
    model.fit(X_train_scaled, y_train)

    joblib.dump(model, "model.pkl")
    joblib.dump(scaler, "scaler.pkl")

    print("Model trained and saved successfully.")