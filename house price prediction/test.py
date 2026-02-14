import joblib
import pandas as pd

# LOAD
model = joblib.load("models/house_model.pkl")
scaler = joblib.load("models/scaler.pkl")
features = joblib.load("models/features.pkl")

# NEW HOUSE DATA (CHANGE VALUES HERE)
new_house = {
    'area': 5000,
    'bedrooms': 3,
    'bathrooms': 2,
    'stories': 2,
    'mainroad': 1,
    'guestroom': 0,
    'basement': 1,
    'hotwaterheating': 0,
    'airconditioning': 1,
    'parking': 2,
    'prefarea': 1,
    'furnishingstatus_semi-furnished':0,
    'furnishingstatus_unfurnished':1
}

df = pd.DataFrame([new_house])

# IMPORTANT: keep same column order as training
df = df[features]

# SCALE
df_scaled = scaler.transform(df)

# PREDICT
price = model.predict(df_scaled)

print("Predicted house price =", int(price[0]))
