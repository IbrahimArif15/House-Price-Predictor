import train
import evaluate
import prediction

# Asking user for what action they want to perfom.
if __name__ == "__main__":
    
    while True:
        user_input = input("Predict (p), Evaluate(e) or train (t): ")
        if user_input.lower() == "p" or user_input == "e" or user_input == "t":
            break
    
    if user_input == "p":
        while True:
            prediction.predict_price()
                      
            answer = input("Predict again? (y/n)")
            if answer == "n":
                break
    
    if user_input == "e":
        while True:
            evaluate.evaluate()
            
            answer = input("Evaluate again? (y/n)")
            if answer == "n":
                break
        
    if user_input == "t":
        while True:
            train.train_model()
            
            answer = input("Train again? (y/n)")
            if answer == "n":
                break
