from nasa_client import fetch_temperature
from analysis import monthly_average, plot_monthly
from nasa_client import fetch_temperature
from analysis import monthly_average, plot_monthly


def main():
    # São Paulo - Brazil
    latitude = -23.55
    longitude = -46.63

    start_date = 20220101
    end_date = 20221231

    print("Fetching data from NASA POWER API...")
    raw_data = fetch_temperature(
        lat=latitude,
        lon=longitude,
        start=start_date,
        end=end_date
    )

    print("Processing data...")
    monthly_df = monthly_average(raw_data)

    print("\nMonthly Average Temperature:")
    print(monthly_df)

    print("\nGenerating plot...")
    plot_monthly(monthly_df)


if __name__ == "__main__":
    main()
