import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

# ==============================
# CONFIG
# ==============================

st.set_page_config(page_title="AI Real Estate Valuation", layout="wide")
st.title("🏠 AI-Powered Real Estate Valuation System")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "real_estate.csv")
MODEL_PATH = os.path.join(BASE_DIR, "model", "rf_model.pkl")

# ==============================
# LOAD DATA
# ==============================

data = pd.read_csv(DATA_PATH, sep=None, engine="python")

if data.shape[1] < 2:
    st.error("Dataset not loaded correctly.")
    st.stop()

# ==============================
# TRAIN OR LOAD MODEL
# ==============================

if not os.path.exists(MODEL_PATH) or os.path.getsize(MODEL_PATH) == 0:

    st.info("Training model...")

    X = data.iloc[:, 1:-1]
    y = data.iloc[:, -1]

    X = X.select_dtypes(include=np.number)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor(
        n_estimators=200,
        max_depth=10,
        random_state=42
    )

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    r2 = r2_score(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    mae = mean_absolute_error(y_test, y_pred)

    joblib.dump(model, MODEL_PATH)

    st.success("Model trained successfully!")

    col1, col2, col3 = st.columns(3)
    col1.metric("R² Score", round(r2, 3))
    col2.metric("RMSE", round(rmse, 3))
    col3.metric("MAE", round(mae, 3))

else:
    model = joblib.load(MODEL_PATH)

# ==============================
# USER INPUT
# ==============================

st.header("Enter Property Details")

col1, col2 = st.columns(2)

with col1:
    age = st.slider("House Age (years)", 0, 50, 10)
    distance = st.slider("Distance to MRT (meters)", 0, 6000, 300)
    stores = st.slider("Nearby Convenience Stores", 0, 15, 5)

with col2:
    area = st.number_input("Total Area (Ping)", 10, 200, 30)
    location = st.selectbox(
        "Location Type",
        ["Premium Area", "Urban Area", "Suburban Area"]
    )

# Location mapping
if location == "Premium Area":
    latitude = 24.98
    longitude = 121.54
elif location == "Urban Area":
    latitude = 24.96
    longitude = 121.53
else:
    latitude = 24.94
    longitude = 121.50

date = 2013.0

# ==============================
# LIVE PREDICTION
# ==============================

input_data = np.array([[date,
                        age,
                        distance,
                        stores,
                        latitude,
                        longitude]])

prediction = model.predict(input_data)[0]

# Currency conversion
price_ntd = prediction * 10000
price_inr = price_ntd * 2.6
total_value = price_inr * area

st.success(f"💰 Price per Ping: ₹{round(price_inr,0):,}")
st.info(f"🏠 Total Estimated Value: ₹{round(total_value,0):,}")

# ==============================
# DYNAMIC GRAPHS
# ==============================

st.header("📊 Dynamic Analytics")

# 1️⃣ Price vs Distance (Live)
distance_range = np.linspace(0, 6000, 100)
distance_prices = []

for d in distance_range:
    row = np.array([[date, age, d, stores, latitude, longitude]])
    distance_prices.append(model.predict(row)[0])

fig1, ax1 = plt.subplots(figsize=(8,4))
ax1.plot(distance_range, distance_prices)
ax1.axvline(distance, linestyle="--")
ax1.set_xlabel("Distance to MRT")
ax1.set_ylabel("Predicted Price")
ax1.set_title("Live Price vs Distance")
st.pyplot(fig1)

# 2️⃣ Price vs Age (Live)
age_range = np.linspace(0, 50, 100)
age_prices = []

for a in age_range:
    row = np.array([[date, a, distance, stores, latitude, longitude]])
    age_prices.append(model.predict(row)[0])

fig2, ax2 = plt.subplots(figsize=(8,4))
ax2.plot(age_range, age_prices, color="green")
ax2.axvline(age, linestyle="--", color="red")
ax2.set_xlabel("House Age")
ax2.set_ylabel("Predicted Price")
ax2.set_title("Live Price vs Age")
st.pyplot(fig2)

# 3️⃣ Market Distribution Comparison
st.subheader("Market Comparison")

fig3, ax3 = plt.subplots(figsize=(8,4))
sns.histplot(data.iloc[:,-1], kde=True, ax=ax3)
ax3.axvline(prediction, color="red", linewidth=3)
ax3.set_title("Your Property vs Market Prices")
st.pyplot(fig3)

# 4️⃣ Feature Importance
st.subheader("Feature Importance")

feature_names = data.columns[1:-1]
importances = model.feature_importances_

fig4, ax4 = plt.subplots(figsize=(8,4))
ax4.barh(feature_names, importances)
ax4.set_title("Feature Importance")
st.pyplot(fig4)
