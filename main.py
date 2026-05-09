from src.data_cleaning import load_and_clean_data
from src.eda_analysis import (
    top_countries_analysis,
    death_rate_analysis,
    daily_trend_analysis
)

from src.ml_prediction import train_prediction_model

print("\nCOVID-19 GLOBAL ANALYTICS SYSTEM")
print("----------------------------------")

# Load dataset
df = load_and_clean_data()

# EDA
top_countries_analysis(df)

death_rate_analysis(df)

daily_trend_analysis(df)

# ML Prediction
train_prediction_model(df)

print("\nProject Completed Successfully!")