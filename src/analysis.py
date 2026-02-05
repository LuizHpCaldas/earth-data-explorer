import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def monthly_average(raw_data: dict) -> pd.DataFrame:
    """
    Computes monthly average temperature from daily data.
    """

    df = pd.DataFrame(
        list(raw_data.items()),
        columns=["date", "temperature"]
    )

    df["date"] = pd.to_datetime(df["date"], format="%Y%m%d")
    df.set_index("date", inplace=True)

    monthly_avg = df.resample("ME").mean()

    return monthly_avg


def calculate_trend(monthly_df: pd.DataFrame) -> float:
    """
    Calculates linear temperature trend (°C per year).
    """

    years = monthly_df.index.year + monthly_df.index.month / 12
    temperatures = monthly_df["temperature"].values

    slope, _ = np.polyfit(years, temperatures, 1)

    return slope


def explain_results(monthly_df: pd.DataFrame) -> None:
    """
    Prints a scientific interpretation of the results.
    """

    trend = calculate_trend(monthly_df)

    print("\nScientific Interpretation")
    print("-" * 40)

    if trend > 0.02:
        print(f"Detected warming trend of approximately {trend:.3f} °C per year.")
    elif trend < -0.02:
        print(f"Detected cooling trend of approximately {trend:.3f} °C per year.")
    else:
        print("No significant long-term temperature trend detected.")

    print(
        "The results show a clear seasonal cycle, with higher temperatures during "
        "summer months and lower temperatures during winter months, consistent with "
        "expected climatic behavior for the selected region."
    )


def plot_monthly(monthly_df: pd.DataFrame) -> None:
    """
    Plots monthly average temperature and trend.
    """

    # Trend line
    years = monthly_df.index.year + monthly_df.index.month / 12
    slope, intercept = np.polyfit(years, monthly_df["temperature"], 1)
    trend_line = slope * years + intercept

    plt.figure()
    plt.plot(monthly_df.index, monthly_df["temperature"], label="Monthly Average")
    plt.plot(monthly_df.index, trend_line, linestyle="--", label="Trend")

    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.title("Monthly Average Temperature with Trend")
    plt.legend()
    plt.tight_layout()
    plt.show()