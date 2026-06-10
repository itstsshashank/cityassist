import requests

FALLBACK = {
    "bengaluru": {"lat": 12.9716, "lon": 77.5946, "label": "Bengaluru, Karnataka"},
    "bangalore": {"lat": 12.9716, "lon": 77.5946, "label": "Bengaluru, Karnataka"},
    "rajankunte": {"lat": 13.1692, "lon": 77.5673, "label": "Rajankunte, Bengaluru"},
    "yelahanka": {"lat": 13.1007, "lon": 77.5963, "label": "Yelahanka, Bengaluru"},
    "delhi": {"lat": 28.6139, "lon": 77.2090, "label": "Delhi"},
    "mumbai": {"lat": 19.0760, "lon": 72.8777, "label": "Mumbai"},
    "chennai": {"lat": 13.0827, "lon": 80.2707, "label": "Chennai"},
}

def geocode_city(city):
    key = (city or "").strip().lower()
    if key in FALLBACK:
        return FALLBACK[key]

    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {"name": city, "count": 1, "language": "en", "format": "json"}

    try:
        r = requests.get(url, params=params, timeout=3)
        r.raise_for_status()
        data = r.json()
        results = data.get("results", [])
        if results:
            x = results[0]
            label = ", ".join([p for p in [x.get("name"), x.get("admin1"), x.get("country")] if p])
            return {"lat": float(x["latitude"]), "lon": float(x["longitude"]), "label": label}
    except Exception:
        pass

    # last fallback to Bengaluru, because app should still run
    return FALLBACK["bengaluru"]
