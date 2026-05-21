import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import joblib
from arrival_prediction_model import predict_arrival_next_hour
import os
import pandas as pd


BASE_DIR = os.path.dirname(os.path.abspath(__file__))


CSV_PATH = os.path.join(BASE_DIR, "..", "queue_training_data.csv")


df = pd.read_csv(CSV_PATH)



df = pd.read_csv("./queue_training_data.csv")  


df['Prev_Hour_Arrival'] = df['Arrival_Rate'].shift(1).fillna(df['Arrival_Rate'].mean())
df['Prev_Day_Same_Hour'] = df['Arrival_Rate'].shift(24).fillna(df['Arrival_Rate'].mean())
df['Hour_of_Day'] = df.index % 24  # simple feature if Hour info not present

X = df[['Hour_of_Day', 'Prev_Hour_Arrival', 'Prev_Day_Same_Hour']]
y = df['Arrival_Rate']


model = LinearRegression()
model.fit(X, y)

joblib.dump(model, "arrival_prediction_model.pkl")


def predict_arrival_next_hour(df_input):
    """
    Input: historical dataframe with Arrival_Rate
    Output: dataframe of next hour arrival prediction
    """
    last_row = df_input.iloc[-1]
    hour = (len(df_input)) % 24
    prev_hour = last_row['Arrival_Rate']
    prev_day = df_input['Arrival_Rate'].iloc[-24] if len(df_input) >= 24 else df_input['Arrival_Rate'].mean()

    X_new = pd.DataFrame([{
        'Hour_of_Day': hour,
        'Prev_Hour_Arrival': prev_hour,
        'Prev_Day_Same_Hour': prev_day
    }])
    
    pred = model.predict(X_new)[0]
    return max(0, round(pred, 2))  