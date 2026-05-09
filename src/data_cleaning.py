import pandas as pd

def load_and_clean_data():

    print("Loading dataset...")

    df = pd.read_csv("data/covid_19_clean_complete.csv")

    print("Dataset loaded successfully!")

    # Convert date column
    df['Date'] = pd.to_datetime(df['Date'])

    # Fill missing values
    df = df.fillna(0)

    # Remove duplicates
    df = df.drop_duplicates()

    print("Data cleaned successfully!")

    return df