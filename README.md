# 🏡 AI-Powered Real Estate Valuation System

An AI-powered web application that predicts house prices based on property features using Machine Learning. The application is built with **Python**, **Scikit-learn**, and **Streamlit**, allowing users to estimate property values through an interactive interface.

---

## 📌 Project Overview

This project uses a Machine Learning model to estimate the price of residential properties based on important factors such as:

- House Age
- Distance to the Nearest MRT Station
- Number of Nearby Convenience Stores
- Latitude
- Longitude

The application also provides multiple visualizations to help users understand the prediction and analyze the impact of different features.

---

## ✨ Features

- ✅ Predict house prices instantly
- ✅ Interactive Streamlit web interface
- ✅ Live Price vs Distance visualization
- ✅ Live Price vs House Age visualization
- ✅ Market Price Distribution comparison
- ✅ Feature Importance graph
- ✅ Random Forest Regression model
- ✅ Easy-to-use property input form

---

## 📂 Project Structure

```
HOUSE_PREDICTION/
│
├── data/
│   └── real_estate.csv
│
├── model/
│   └── rf_model.pkl
│
├── app.py
├── requirements.txt
└── README.md
```

---

## 🧠 Machine Learning Model

**Algorithm Used**

- Random Forest Regressor

### Why Random Forest?

- High prediction accuracy
- Handles non-linear relationships
- Reduces overfitting
- Provides Feature Importance
- Robust on structured datasets

---

## 📊 Dataset Information

The dataset contains real estate transaction records with the following features:

| Feature | Description |
|----------|-------------|
| Transaction Date | Date of property transaction |
| House Age | Age of the property |
| Distance to MRT | Distance to nearest MRT station |
| Convenience Stores | Number of nearby stores |
| Latitude | Property latitude |
| Longitude | Property longitude |
| House Price | Target variable |

---

## 📈 Visualizations

The application provides:

### Live Price vs Distance

Shows how predicted house prices change with distance from MRT stations.

---

### Live Price vs House Age

Illustrates the relationship between house age and predicted price.

---

### Property vs Market Distribution

Compares the predicted price of your property with the market price distribution.

---

### Feature Importance

Displays which features contribute most to price prediction.

---

## 💻 Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Joblib

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/Shameendudekula/AI-Real-Estate-Valuation-System.git
```

Move into the project folder:

```bash
cd AI-Real-Estate-Valuation-System
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## 🚀 Usage

1. Open the Streamlit application.
2. Enter the property details.
3. Click the prediction button.
4. View the estimated property price.
5. Explore interactive graphs and feature importance.

---

## 📷 Application Screenshots

### Home Page

![Home Page](screenshots/home.png)

---


### Live Analytics
![Market Comparison](screenshots/market_comparison.png)

![Price vs Age](screenshots/price_vs_age.png)

![Price vs Distance](screenshots/price_vs_distance.png)

---

### Feature Importance

![Feature Importance](screenshots/feature_importance.png)

---

## 📊 Future Improvements

- Hyperparameter tuning
- Support multiple ML algorithms
- Model comparison dashboard
- Map-based visualization
- Price trend forecasting
- Cloud deployment
- User authentication
- Database integration

---

## 🎯 Learning Outcomes

Through this project I learned:

- Data preprocessing
- Machine Learning workflow
- Random Forest Regression
- Model serialization
- Streamlit application development
- Data visualization
- Feature engineering
- Git and GitHub project management

---

## 👨‍💻 Author

**Dudekula Shameen**

B.Tech CSE (3rd Year)

JNTUA

GitHub:
https://github.com/Shameendudekula

---

## 📜 License

This project is developed for educational and academic purposes.

Feel free to use and modify it for learning purposes.

---

## ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub.