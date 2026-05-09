import matplotlib.pyplot as plt

def top_countries_analysis(df):

    # Group only numeric columns
    latest = df.groupby('Country/Region').sum(numeric_only=True)

    top_cases = latest.sort_values(
        by='Confirmed',
        ascending=False
    ).head(10)

    plt.figure(figsize=(12,6))

    plt.bar(
        top_cases.index,
        top_cases['Confirmed']
    )

    plt.xticks(rotation=45)

    plt.title("Top 10 Countries by Confirmed Cases")

    plt.xlabel("Country")

    plt.ylabel("Confirmed Cases")

    plt.tight_layout()

    plt.savefig("images/top_countries.png")

    print("Top countries chart saved!")


def death_rate_analysis(df):

    latest = df.groupby('Country/Region').sum(numeric_only=True)

    top_deaths = latest.sort_values(
        by='Deaths',
        ascending=False
    ).head(10)

    plt.figure(figsize=(12,6))

    plt.bar(
        top_deaths.index,
        top_deaths['Deaths']
    )

    plt.xticks(rotation=45)

    plt.title("Top 10 Countries by Deaths")

    plt.xlabel("Country")

    plt.ylabel("Deaths")

    plt.tight_layout()

    plt.savefig("images/top_deaths.png")

    print("Death rate chart saved!")


def daily_trend_analysis(df):

    daily = df.groupby('Date').sum(numeric_only=True)

    plt.figure(figsize=(12,6))

    plt.plot(
        daily.index,
        daily['Confirmed']
    )

    plt.title("Global Confirmed Cases Trend")

    plt.xlabel("Date")

    plt.ylabel("Confirmed Cases")

    plt.tight_layout()

    plt.savefig("images/global_trend.png")

    print("Global trend chart saved!")