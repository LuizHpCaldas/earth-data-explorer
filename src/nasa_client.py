import requests

BASE_URL = "https://power.larc.nasa.gov/api/temporal/daily/point"


def fetch_temperature(lat: float, lon: float, start: int, end: int) -> dict:
    """
    Fetch daily near-surface air temperature (T2M) from NASA POWER API.

    :param lat: Latitude
    :param lon: Longitude
    :param start: Start date (YYYYMMDD)
    :param end: End date (YYYYMMDD)
    :return: Dictionary with date -> temperature
    """

    params = {
        "parameters": "T2M",
        "community": "RE",
        "latitude": lat,
        "longitude": lon,
        "start": start,
        "end": end,
        "format": "JSON"
    }

    response = requests.get(BASE_URL, params=params, timeout=30)
    response.raise_for_status()

    data = response.json()

    return data["properties"]["parameter"]["T2M"]
