import requests

CODES = {
    0: "clear",
    1: "mostly clear",
    2: "partly cloudy",
    3: "cloudy",
    45: "fog",
    48: "fog",
    51: "light drizzle",
    53: "drizzle",
    55: "heavy drizzle",
    61: "light rain",
    63: "rain",
    65: "heavy rain",
    80: "rain showers",
    81: "rain showers",
    82: "heavy showers",
    95: "thunderstorm",
}
RAIN = {51, 53, 55, 61, 63, 65, 80, 81, 82, 95}

def fetch_weather(lat, lon):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,wind_speed_10m,weather_code",
        "timezone": "auto",
    }
    try:
        r = requests.get(url, params=params, timeout=3)
        r.raise_for_status()
        cur = r.json().get("current", {})
        code = cur.get("weather_code")
        return {
            "temp": cur.get("temperature_2m", "N/A"),
            "wind": cur.get("wind_speed_10m", "N/A"),
            "condition": CODES.get(code, "weather available"),
            "rainy": code in RAIN,
        }
    except Exception:
        return None
