# ⚡ PJM Hourly Energy Consumption Forecast Using LSTM

## 📌 Project Overview

This project focuses on forecasting hourly electricity consumption using the PJM Hourly Energy Consumption dataset. The objective is to analyze historical energy usage patterns and build an accurate forecasting model capable of predicting future energy demand. Both Machine Learning (XGBoost) and Deep Learning (LSTM) models were developed and evaluated. Based on model performance, the LSTM model was selected as the final forecasting model.

---

## 🎯 Business Objective

* Analyze historical hourly energy consumption data.
* Identify consumption trends and seasonal patterns.
* Build forecasting models using XGBoost and LSTM.
* Compare model performance using evaluation metrics.
* Forecast hourly energy consumption for the next 30 days (720 hours).
* Deploy the forecasting model using Streamlit.

---

## 📂 Dataset

* **Dataset:** PJM Hourly Energy Consumption
* **Source:** PJM Interconnection LLC
* **Frequency:** Hourly
* **Target Variable:** PJMW_MW (Energy Consumption in Megawatts)

---

## 🛠 Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn
* TensorFlow / Keras
* XGBoost
* Streamlit

---

## 📊 Project Workflow

1. Data Collection
2. Data Preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature Engineering
5. Model Building

   * XGBoost
   * LSTM
6. Model Evaluation
7. 30-Day Energy Forecasting
8. Streamlit Deployment

---

## 📈 Exploratory Data Analysis

The dataset was analyzed to understand:

* Overall energy consumption trends
* Hourly consumption patterns
* Monthly and seasonal variations
* Time-series characteristics

Key findings include:

* Higher energy demand during evening hours.
* Seasonal variation in electricity consumption.
* Strong temporal patterns suitable for time-series forecasting.

---

## 🤖 Models Used

### XGBoost Regressor

Performance:

* MAE: **331.59**
* RMSE: **463.48**
* R² Score: **0.782**

### LSTM (Long Short-Term Memory)

Performance:

* MAE: **98.58**
* RMSE: **153.39**
* R² Score: **0.978**

The LSTM model achieved the best performance and was selected for future forecasting.

---

## 🔮 30-Day Forecast

The trained LSTM model was used to forecast hourly energy consumption for the next **30 days (720 hours)**.

Forecast results were visualized and exported for further analysis.

---

## 🚀 Streamlit Deployment

The project includes an interactive Streamlit dashboard featuring:

* Model performance metrics
* 30-day energy forecast visualization
* Forecast insights
* Forecast data table
* CSV download option

---

## 📁 Project Structure

```text
PJM-Energy-Forecast/
│
├── Dataset/
│   └── PJMW_hourly.csv
│
├── Notebook/
│   └── PJM_Energy_Forecast.ipynb
│
├── Deployment/
│   ├── app.py
│   ├── requirements.txt
│   └── PJMW_30_Day_Forecast.csv
│
├── Images/
│
├── README.md
│
└── LICENSE
```

---

## 📌 Results

| Model   |       MAE |       RMSE |  R² Score |
| ------- | --------: | ---------: | --------: |
| XGBoost |    331.59 |     463.48 |     0.782 |
| LSTM    | **98.58** | **153.39** | **0.978** |

---

## 📷 Screenshots

Add screenshots of:

* EDA Visualizations
* Actual vs Predicted Graph
* 30-Day Forecast
* Streamlit Dashboard

---

## 📌 Future Improvements

* Integrate weather and holiday data.
* Improve long-term forecasting accuracy.
* Deploy the application to Streamlit Community Cloud or another cloud platform.
* Add real-time prediction capability.

---

## 👨‍💻 Author

**Ragul R**

B.Tech Information Technology

Data Science | Machine Learning | AI Enthusiast

This README is professional, ATS-friendly, and suitable for a GitHub portfolio. Replace the screenshot placeholders with images of your EDA, forecasting results, and Streamlit dashboard before publishing.
