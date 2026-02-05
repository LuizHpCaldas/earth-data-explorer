import requests


def fetch_temperature_data(
    latitude: float,
    longitude: float,
    start_year: int,
    end_year: int
) -> dict:
    """
    Fetches daily near-surface air temperature (T2M) data
    from NASA POWER API.
    """

    url = "https://power.larc.nasa.gov/api/temporal/daily/point"

    params = {
        "parameters": "T2M",
        "community": "RE",
        "longitude": longitude,
        "latitude": latitude,
        "start": f"{start_year}0101",
        "end": f"{end_year}1231",
        "format": "JSON"
    }

    response = requests.get(url, params=params)
    response.raise_for_status()

    data = response.json()

    temperature_data = data["properties"]["parameter"]["T2M"]

    return temperature_data