# House Price Predictor

## What does this project do?
This project uses a Machine Learning algorithm to predict the price of a house based on training data with which it is provided.

## Overview
The "main.py" file is used for running all the other three files (prediction, evaluate, train)

The "prediction.py" file is for the main use of this application which is to predict the price.

The "evaluate.py" file is to get an overview of the perfomance of the algorithm (For nerds).

The "train.py" is used to train the algorithm with data from "trainingdata.csv".
### Note:
Only ever run main.py.

if it has not been trained ever, the program trains it on the first execution automatically.

## I/O
On choosing prediction after running main.py, you are asked for the house size and number of rooms.
The algorithm calculates and prints an estimate of House Price based on training data.

## Important Note
Inside the code, the random_state should always be the same everywhere. It is currently set to 42.