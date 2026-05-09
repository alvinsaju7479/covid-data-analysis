import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


st.set_page_config(
    page_title="COVID-19 Analytics Dashboard",
    layout="wide"
)

st.title("COVID-19 Global Analytics Dashboard")


df = pd.read_csv("data/covid_19_clean_complete.csv")
df['Date'] = pd.to_datetime(df['Date'])

df = df.fillna(0)


st.subheader("Dataset Preview")

st.dataframe(df.head())


country = st.selectbox(
    "Select Country",
    sorted(df['Country/Region'].unique())
)


country_data = df[
    df['Country/Region'] == country
]
country_trend = country_data.groupby('Date').sum(numeric_only=True)

latest = country_trend.iloc[-1]

col1, col2, col3 = st.columns(3)

col1.metric(
    "Confirmed Cases",
    f"{int(latest['Confirmed']):,}"
)

col2.metric(
    "Deaths",
    f"{int(latest['Deaths']):,}"
)

col3.metric(
    "Recovered",
    f"{int(latest['Recovered']):,}"
)

st.subheader(f"{country} Confirmed Cases Trend")

fig, ax = plt.subplots(figsize=(12,5))

ax.plot(
    country_trend.index,
    country_trend['Confirmed']
)

ax.set_xlabel("Date")

ax.set_ylabel("Confirmed Cases")

ax.set_title(f"COVID-19 Confirmed Cases in {country}")

st.pyplot(fig)

st.subheader(f"{country} Death Trend")

fig2, ax2 = plt.subplots(figsize=(12,5))

ax2.plot(
    country_trend.index,
    country_trend['Deaths']
)

ax2.set_xlabel("Date")

ax2.set_ylabel("Deaths")

ax2.set_title(f"COVID-19 Deaths in {country}")

st.pyplot(fig2)


st.subheader(f"{country} Recovery Trend")

fig3, ax3 = plt.subplots(figsize=(12,5))

ax3.plot(
    country_trend.index,
    country_trend['Recovered']
)

ax3.set_xlabel("Date")

ax3.set_ylabel("Recovered")

ax3.set_title(f"COVID-19 Recoveries in {country}")

st.pyplot(fig3)

st.subheader("Country Data")

st.dataframe(country_data.tail())