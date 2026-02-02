import pandas as pd
import matplotlib.pyplot as plt


def monthly_average(raw_data: dict) -> pd.DataFrame:
    """
    Convert raw daily data into monthly average temperature.

    :param raw_data: dict with date -> temperature
    :return: pandas DataFrame with monthly averages
    """

    df = pd.DataFrame.from_dict(
        raw_data,
        orient="index",
        columns=["temperature"]
    )

    df.index = pd.to_datetime(df.index)
    df.sort_index(inplace=True)

    monthly = df.resample("ME").mean()

    return monthly


def plot_monthly(df: pd.DataFrame) -> None:
    """
    Plot monthly average temperature.

    :param df: DataFrame with monthly averages
    """

    df.plot(legend=False)
    plt.title("Monthly Average Air Temperature (2m)")
    plt.xlabel("Month")
    plt.ylabel("Temperature (°C)")
    plt.grid(True)
    plt.tight_layout()
    plt.show()
