import joblib
import numpy as np
import train

# If model hasnt been trained yet, it automatically trains it
try:
    model = joblib.load("model.pkl")
    scaler = joblib.load("scaler.pkl")
except FileNotFoundError:
    train.train_model()
    exit()

# Predicting a Price by user input
def predict_price():

    # User Input
    while True:
        try:
            size = float(input("Enter House Size: "))
            rooms = int(input("Enter rooms: "))
            if size > 0 and rooms > 0:
                break
            else:
                print("Invalid Input")    
        except ValueError:
            print("Invalid Input")
            continue
    
    # Feature Scaling user input
    user_input = np.array([[size, rooms]]) 
    user_input_scaled = scaler.transform(user_input)

    prediction = model.predict(user_input_scaled)[0]

    print(f"Predicted Price: ${prediction:,.2f}")
