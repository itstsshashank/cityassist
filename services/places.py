import math
import requests

HEADERS = {"User-Agent": "CityAssistAI-V4-StudentProject/1.0"}
OVERPASS = "https://overpass-api.de/api/interpreter"

FALLBACK_PLACES = [
    # North Bengaluru / Rajankunte / Yelahanka useful demo data
    {"name": "Cafe Coffee Day - Yelahanka", "lat": 13.1005, "lon": 77.5967, "category": "food", "address": "Yelahanka, Bengaluru"},
    {"name": "Third Wave Coffee - Yelahanka", "lat": 13.0949, "lon": 77.5944, "category": "food", "address": "Yelahanka New Town, Bengaluru"},
    {"name": "Udupi Upahar - Yelahanka", "lat": 13.1001, "lon": 77.5896, "category": "food", "address": "Yelahanka, Bengaluru"},
    {"name": "Nandi Upachar - Airport Road", "lat": 13.1846, "lon": 77.6462, "category": "food", "address": "Airport Road, Bengaluru"},
    {"name": "Aster CMI Hospital", "lat": 13.0505, "lon": 77.5925, "category": "medical", "address": "Hebbal, Bengaluru"},
    {"name": "Cytecare Hospitals", "lat": 13.1169, "lon": 77.5899, "category": "medical", "address": "Yelahanka, Bengaluru"},
    {"name": "Government Hospital Yelahanka", "lat": 13.1019, "lon": 77.5929, "category": "medical", "address": "Yelahanka, Bengaluru"},
    {"name": "Apollo Pharmacy Yelahanka", "lat": 13.0981, "lon": 77.5935, "category": "medical", "address": "Yelahanka, Bengaluru"},
    {"name": "Yelahanka Lake", "lat": 13.1067, "lon": 77.5978, "category": "fun", "address": "Yelahanka, Bengaluru"},
    {"name": "Jakkur Lake", "lat": 13.0789, "lon": 77.6094, "category": "fun", "address": "Jakkur, Bengaluru"},
    {"name": "Lumbini Gardens", "lat": 13.0436, "lon": 77.6090, "category": "fun", "address": "Nagavara Lake, Bengaluru"},
    {"name": "Elements Mall", "lat": 13.0451, "lon": 77.6269, "category": "indoor", "address": "Nagavara, Bengaluru"},
    {"name": "RMZ Galleria Mall", "lat": 13.0958, "lon": 77.5942, "category": "indoor", "address": "Yelahanka, Bengaluru"},
    {"name": "INOX RMZ Galleria", "lat": 13.0960, "lon": 77.5941, "category": "indoor", "address": "RMZ Galleria, Yelahanka"},
    # central Bengaluru fallback
    {"name": "Cubbon Park", "lat": 12.9763, "lon": 77.5929, "category": "fun", "address": "Central Bengaluru"},
    {"name": "Church Street Social", "lat": 12.9757, "lon": 77.6044, "category": "food", "address": "Church Street, Bengaluru"},
    {"name": "Indian Coffee House", "lat": 12.9756, "lon": 77.6011, "category": "food", "address": "MG Road, Bengaluru"},
    {"name": "Vidhana Soudha", "lat": 12.9796, "lon": 77.5907, "category": "fun", "address": "Bengaluru"},
]

def dist_km(lat1, lon1, lat2, lon2):
    r = 6371
    p1 = math.radians(lat1)
    p2 = math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return round(r * 2 * math.atan2(math.sqrt(a), math.sqrt(1-a)), 2)

def add_distances(items, lat, lon):
    out = []
    for item in items:
        x = item.copy()
        x["distance_km"] = dist_km(lat, lon, x["lat"], x["lon"])
        out.append(x)
    out.sort(key=lambda p: p["distance_km"])
    return out

def fallback_by_mode(lat, lon, mode, radius_m, limit):
    allowed = {
        "food": {"food"},
        "medical": {"medical"},
        "fun": {"fun"},
        "indoor": {"indoor", "food"},
        "mixed": {"food", "medical", "fun", "indoor"},
    }.get(mode, {"food", "medical", "fun", "indoor"})

    rows = [p for p in FALLBACK_PLACES if p["category"] in allowed]
    rows = add_distances(rows, lat, lon)

    # Do not return empty just because user is slightly far. Show nearest city results.
    inside = [p for p in rows if p["distance_km"] <= max(radius_m/1000, 25)]
    return (inside or rows)[:limit]

def overpass_filters(mode):
    if mode == "food":
        return ['node["amenity"~"restaurant|cafe|fast_food|food_court"]', 'way["amenity"~"restaurant|cafe|fast_food|food_court"]']
    if mode == "medical":
        return ['node["amenity"~"clinic|doctors|hospital|pharmacy|dentist"]', 'way["amenity"~"clinic|doctors|hospital|pharmacy|dentist"]']
    if mode == "fun":
        return ['node["leisure"~"park|garden"]', 'way["leisure"~"park|garden"]', 'node["tourism"~"attraction|museum|gallery"]', 'way["tourism"~"attraction|museum|gallery"]']
    if mode == "indoor":
        return ['node["amenity"~"cafe|restaurant|cinema|library"]', 'way["amenity"~"cafe|restaurant|cinema|library"]', 'node["shop"~"mall"]', 'way["shop"~"mall"]']
    return ['node["amenity"~"restaurant|cafe|clinic|doctors|hospital|cinema"]', 'way["amenity"~"restaurant|cafe|clinic|doctors|hospital|cinema"]']

def category_from_tags(tags):
    amenity = tags.get("amenity", "")
    tourism = tags.get("tourism", "")
    leisure = tags.get("leisure", "")
    shop = tags.get("shop", "")
    if amenity in ["restaurant", "cafe", "fast_food", "food_court"]:
        return "food"
    if amenity in ["clinic", "doctors", "hospital", "pharmacy", "dentist"]:
        return "medical"
    if tourism or leisure:
        return "fun"
    if shop == "mall" or amenity in ["cinema", "library"]:
        return "indoor"
    return "mixed"

def address_from_tags(tags):
    parts = [tags.get(k) for k in ["addr:housenumber", "addr:street", "addr:suburb", "addr:city"] if tags.get(k)]
    return ", ".join(parts) if parts else "Address from OpenStreetMap"

def search_overpass(lat, lon, mode, radius_m, limit):
    lines = []
    for f in overpass_filters(mode):
        lines.append(f"{f}(around:{radius_m},{lat},{lon});")
    query = f"""
    [out:json][timeout:8];
    (
      {' '.join(lines)}
    );
    out center tags {limit};
    """
    try:
        r = requests.post(OVERPASS, data={"data": query}, headers=HEADERS, timeout=6)
        r.raise_for_status()
        data = r.json()
        out, seen = [], set()
        for e in data.get("elements", []):
            tags = e.get("tags", {})
            name = tags.get("name") or tags.get("brand")
            plat = e.get("lat") or e.get("center", {}).get("lat")
            plon = e.get("lon") or e.get("center", {}).get("lon")
            if not name or plat is None or plon is None:
                continue
            key = (name.lower(), round(float(plat), 4), round(float(plon), 4))
            if key in seen:
                continue
            seen.add(key)
            out.append({
                "name": name,
                "lat": float(plat),
                "lon": float(plon),
                "category": category_from_tags(tags),
                "address": address_from_tags(tags),
                "distance_km": dist_km(lat, lon, float(plat), float(plon)),
            })
        out.sort(key=lambda p: p["distance_km"])
        return out[:limit], "OpenStreetMap live"
    except Exception as e:
        return [], f"OpenStreetMap failed: {str(e)[:80]}"

def get_places(lat, lon, mode, city, radius_m, limit=18):
    # Always prepare fallback first so the app is never empty.
    fallback = fallback_by_mode(lat, lon, mode, radius_m, limit)

    live, live_source = search_overpass(lat, lon, mode, radius_m, limit)

    if live:
        # Merge live + fallback, remove duplicates.
        combined = live + fallback
        seen, out = set(), []
        for p in combined:
            key = (p["name"].lower(), round(p["lat"], 4), round(p["lon"], 4))
            if key in seen:
                continue
            seen.add(key)
            out.append(p)
        out.sort(key=lambda p: p["distance_km"])
        return {"places": out[:limit], "source": "Live OpenStreetMap + reliable fallback", "debug": live_source}

    return {"places": fallback, "source": "Reliable fallback dataset (live API timed out/no results)", "debug": live_source}
