import argparse

from nasa_client import fetch_temperature_data
from analysis import (
    monthly_average,
    plot_monthly,
    explain_results
)


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Earth Data Explorer - NASA POWER Climate Data Analysis"
    )

    parser.add_argument("--lat", type=float, required=True, help="Latitude")
    parser.add_argument("--lon", type=float, required=True, help="Longitude")
    parser.add_argument("--start", type=int, required=True, help="Start year (YYYY)")
    parser.add_argument("--end", type=int, required=True, help="End year (YYYY)")

    return parser.parse_args()


def main():
    args = parse_arguments()

    print("Fetching data from NASA POWER API...")
    raw_data = fetch_temperature_data(
        latitude=args.lat,
        longitude=args.lon,
        start_year=args.start,
        end_year=args.end
    )

    print("Processing data...")
    monthly_df = monthly_average(raw_data)

    explain_results(monthly_df)

    plot_monthly(monthly_df)


if __name__ == "__main__":
    main()