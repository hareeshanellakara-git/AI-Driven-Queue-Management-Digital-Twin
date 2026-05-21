
# AI Model Training - Waiting Time Prediction
#Random Forest Regressor-- model used

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.cluster import KMeans
from sklearn.metrics import mean_squared_error, r2_score
import joblib


# 1. Load Dataset


df = pd.read_csv("../queue_training_data.csv")

print("Dataset Loaded Successfully")
print(df.head())


# 2. Feature Selection


X = df[[
    "Arrival_Rate",
    "Service_Rate",
    "Counters",
    "Queue_Length"
]]

y = df["Waiting_Time"]


# 3. Train-Test Split


X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training Samples:", len(X_train))
print("Testing Samples:", len(X_test))


# 4. Train Model


model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

print("Model Training Completed")


# 5. Evaluate Model


y_pred = model.predict(X_test)
from sklearn.metrics import r2_score


mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print("Model R2 Score:", round(r2, 4))
joblib.dump({
    "model": model,
    "r2_score": r2,
    "mse": mse
}, "waiting_time_model.pkl")
print("\nModel Evaluation:")
print("Mean Squared Error:", mse)
print("R2 Score:", r2)


# 6. Save Model


joblib.dump(model, "waiting_time_model.pkl")

print("Model saved as waiting_time_model.pkl")


# 7. Peak Hour Detection (Clustering)


cluster_features = df[[
    "Arrival_Rate",
    "Queue_Length"
]]

kmeans = KMeans(n_clusters=3, random_state=42)
df["Crowd_Level"] = kmeans.fit_predict(cluster_features)

df.to_csv("../queue_with_clusters.csv", index=False)

print("Clustering completed and dataset updated.")


# 8. Visualization


plt.figure()
plt.scatter(df["Arrival_Rate"], df["Queue_Length"], c=df["Crowd_Level"])
plt.xlabel("Arrival Rate")
plt.ylabel("Queue Length")
plt.title("Peak Crowd Clustering")
plt.show()