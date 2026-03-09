import pandas as pd
import numpy as np
import pickle
import os
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error

# ===============================
# 1. Load Dataset
# ===============================
df = pd.read_csv("data/Pune_District_Monthwise_Rainfall_2000_2025.csv")

# Sort properly (VERY IMPORTANT for time series)
df = df.sort_values(["Year", "Month"]).reset_index(drop=True)

# ===============================
# 2. Feature Engineering
# ===============================
df["Lag_1"] = df["Rainfall_mm"].shift(1)
df["Rolling_3"] = df["Rainfall_mm"].rolling(3).mean()

df = df.dropna()

# Features and Target
X = df[["Year", "Month", "Lag_1", "Rolling_3"]]
y = df["Rainfall_mm"]

# ===============================
# 3. Time-Based Split (No Leakage)
# ===============================
split_index = int(len(df) * 0.8)

X_train, X_test = X[:split_index], X[split_index:]
y_train, y_test = y[:split_index], y[split_index:]

# ===============================
# 4. Train Model
# ===============================
model = RandomForestRegressor(
    n_estimators=300,
    max_depth=15,
    random_state=42
)

model.fit(X_train, y_train)

# ===============================
# 5. Evaluate Model
# ===============================
y_pred = model.predict(X_test)

r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)

print("\n========== MODEL PERFORMANCE ==========")
print(f"R2 Score: {round(r2 * 100, 2)}%")
print(f"Mean Absolute Error: {round(mae, 2)} mm")
print("=======================================\n")

# ===============================
# 6. Save Model
# ===============================
if not os.path.exists("model"):
    os.makedirs("model")

avg_lag = df["Lag_1"].mean()
avg_roll = df["Rolling_3"].mean()

with open("model/model.pkl", "wb") as f:
    pickle.dump({
        "model": model,
        "avg_lag": avg_lag,
        "avg_roll": avg_roll
    }, f)

print("✅ Model saved successfully!")