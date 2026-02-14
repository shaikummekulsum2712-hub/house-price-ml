import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import r2_score

# make sure models folder exists
os.makedirs("models", exist_ok=True)

# ---------------- LOAD ----------------
df = pd.read_csv('housing.csv', encoding='latin-1')

df = df[['price','area','bedrooms','bathrooms','stories',
         'mainroad','guestroom','basement','hotwaterheating',
         'airconditioning','parking','prefarea','furnishingstatus']]

# ---------------- CLEAN ----------------
cols = ['mainroad','guestroom','basement','hotwaterheating',
        'airconditioning','prefarea']

df[cols] = df[cols].replace({'yes':1,'no':0}).astype(int)

# convert furnishing text → columns
df = pd.get_dummies(df, columns=['furnishingstatus'], drop_first=True)

# ---------------- SPLIT ----------------
X = df.drop('price', axis=1)
y = df['price']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ---------------- SCALE ----------------
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# ---------------- TRAIN ----------------
model = LinearRegression()
model.fit(X_train, y_train)

# ---------------- SCORE ----------------
train_r2 = r2_score(y_train, model.predict(X_train))
test_r2 = r2_score(y_test, model.predict(X_test))

print("Train R2:", train_r2)
print("Test R2:", test_r2)

# ---------------- SAVE ----------------
joblib.dump(model, "models/house_model.pkl")
joblib.dump(scaler, "models/scaler.pkl")
joblib.dump(X.columns.tolist(), "models/features.pkl")

print("Model saved inside models folder ✅")
