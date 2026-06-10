# CityAssist AI V4

CityAssist AI is a live city assistant built with Python and Streamlit.

## Why V4 Works Better

Free public map APIs can be slow or rate-limited. V4 avoids blank screens by using:

1. Fast reliable fallback place dataset
2. Live OpenStreetMap search as enhancement
3. Short API timeout so the app does not keep searching forever
4. Distance calculation from city/GPS location
5. Dark readable dashboard UI

## Features

- Browser location detection
- City fallback geocoding
- Live weather with Open-Meteo
- Cafes, restaurants, clinics, hospitals, pharmacies, parks, malls, and indoor places
- Interactive PyDeck map
- Distance from user/search location
- Safe health support without medicine prescriptions
- City news sidebar
- Search history CSV

## Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Resume Bullet

Built CityAssist AI, a location-based city companion that combines weather, nearby food/clinic/activity search, interactive maps, health-awareness routing, news, and distance calculations using Python, Streamlit, Open-Meteo, OpenStreetMap, and PyDeck.
