# COVID-19 Global Analytics & Machine Learning Dashboard

## Overview

This project is an end-to-end COVID-19 Analytics and Machine Learning system developed using Python, Pandas, Scikit-learn, and Streamlit.

The system analyzes global COVID-19 datasets, visualizes pandemic trends, and predicts future confirmed cases using Machine Learning models.

---

## Features

- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- Country-wise COVID Analysis
- Confirmed Cases Trend Analysis
- Death and Recovery Analysis
- Machine Learning Prediction
- Interactive Streamlit Dashboard
- Real-world Multi-Dataset Integration

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Streamlit

---

## Project Structure

```bash
covid-data-analysis/
│
├── data/
├── dashboard/
├── images/
├── models/
├── notebooks/
├── reports/
├── src/
├── main.py
├── requirements.txt
└── README.md
```

---

## Datasets Used

- covid_19_clean_complete.csv
- country_wise_latest.csv
- day_wise.csv
- full_grouped.csv
- usa_county_wise.csv
- worldometer_data.csv
- covid_data.csv

---

## Machine Learning

The project uses Linear Regression to predict future COVID-19 confirmed cases.

### ML Workflow

1. Data Cleaning
2. Feature Engineering
3. Train-Test Split
4. Model Training
5. Prediction
6. Model Evaluation

---

## Dashboard Features

- Country Selection
- Confirmed Cases Trend
- Death Trend
- Recovery Trend
- Interactive Charts
- Summary Metrics

---

## How to Run

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Main Analytics System

```bash
python3 main.py
```

### Run Streamlit Dashboard

```bash
python3 -m streamlit run dashboard/streamlit_app.py
```

---

## Output

The system generates:
- Analytical Charts
- Trend Graphs
- ML Prediction Graphs
- Interactive Dashboard

---

## Future Improvements

- Random Forest Prediction Model
- LSTM Forecasting
- Heatmaps
- Real-time API Integration
- Tableau/Power BI Dashboard
- Deployment to Cloud

---

## Author

Alvin Saju

MSc Big Data Management & Analytics