# ⚡ PJM Hourly Energy Consumption Forecast Using LSTM

## 📖 Overview

This project focuses on forecasting hourly electricity consumption using the PJM Hourly Energy Consumption dataset. Historical energy usage patterns were analyzed through data preprocessing, exploratory data analysis (EDA), feature engineering, and predictive modeling.

Two forecasting models, **XGBoost** and **Long Short-Term Memory (LSTM)**, were developed and evaluated. The LSTM model achieved the best performance and was used to generate a **30-day (720-hour)** energy consumption forecast. The final model was deployed using **Streamlit** to provide an interactive dashboard for visualization and analysis.

---

## 🎯 Business Objective

- Forecast future hourly electricity consumption.
- Analyze historical energy usage patterns.
- Compare Machine Learning and Deep Learning models.
- Support demand planning and energy resource management.
- Deploy the forecasting model through an interactive web application.

---

## 📊 Dataset

| Attribute | Description |
|-----------|-------------|
| Dataset | PJM Hourly Energy Consumption |
| Target Variable | PJMW_MW |
| Frequency | Hourly |
| Domain | Energy Forecasting |
| Source | PJM Interconnection LLC |

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- TensorFlow / Keras
- XGBoost
- Streamlit

---

## 🔄 Project Workflow

- Data Collection
- Data Preprocessing
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Model Development
  - XGBoost
  - LSTM
- Model Evaluation
- 30-Day Forecast Generation
- Streamlit Deployment

---

## 📈 Exploratory Data Analysis

The dataset was analyzed to identify:

- Hourly consumption patterns
- Seasonal trends
- Long-term energy demand
- Time-based variations
- Data quality issues

---

## 🤖 Model Performance

| Model | MAE | RMSE | R² Score |
|------|------:|------:|------:|
| XGBoost | 331.59 | 463.48 | 0.782 |
| **LSTM** | **98.58** | **153.39** | **0.978** |

**Final Model:** LSTM

---

## 🔮 Forecasting

The trained LSTM model predicts **hourly electricity consumption for the next 30 days (720 hours)** using historical time-series data.

---

## 🚀 Deployment

The forecasting model was deployed using **Streamlit**.

### Dashboard Features

- 📊 Model Performance Metrics
- 📈 30-Day Forecast Visualization
- 📋 Forecast Summary
- 📑 Forecast Data Table
- ⬇️ Download Forecast CSV

---

# 📷 Application Screenshots

## Dashboard

> The Streamlit dashboard displays the model performance metrics, including R² Score, MAE, and RMSE, along with the 30-day energy consumption forecast generated using the LSTM model. It provides an interactive interface for visualizing forecast results and analyzing future energy demand.

![Dashboard]([images/dashboard.png](https://github.com/ragul103/PJM_Hourly_Energy_Consumption_Forecast_Using_LSTM/blob/main/Screenshot%202026-07-27%20215623.png))

---

## Project Summary

> Add your project summary screenshot here.

![Project Summary](https://github.com/ragul103/PJM_Hourly_Energy_Consumption_Forecast_Using_LSTM/blob/main/Screenshot%202026-07-27%20215623.png)

---

## 📂 Project Structure

```
PJM-Hourly-Energy-Forecast/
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
├── images/
│   ├── dashboard.png
│   └── project_summary.png
│
├── README.md
└── LICENSE
```

---

## 📌 Key Results

- Successfully analyzed PJM hourly energy consumption data.
- Developed forecasting models using XGBoost and LSTM.
- Achieved **R² Score of 0.978** using the LSTM model.
- Generated a **30-day hourly energy forecast**.
- Built an interactive Streamlit dashboard for visualization and analysis.

---

## 🔮 Future Enhancements

- Integrate weather data.
- Include holiday and event information.
- Enable real-time forecasting.
- Deploy the application on Streamlit Cloud or other cloud platforms.

---

## 👨‍💻 Author

**Ragul R**

B.Tech Information Technology

Data Science | Machine Learning | Artificial Intelligence

---

⭐ If you found this project useful, consider giving it a star!
