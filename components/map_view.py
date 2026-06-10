import pandas as pd
import pydeck as pdk
import streamlit as st

COLORS = {
    "food": [56, 189, 248, 220],
    "medical": [248, 113, 113, 230],
    "fun": [74, 222, 128, 220],
    "indoor": [216, 180, 254, 230],
    "mixed": [203, 213, 225, 220],
    "center": [251, 146, 60, 255],
}

def show_map(places, lat, lon):
    rows = [{
        "name": "Search center",
        "lat": lat,
        "lon": lon,
        "category": "center",
        "distance_km": 0,
        "color": COLORS["center"],
        "radius": 180,
    }]

    for p in places:
        cat = p.get("category", "mixed")
        rows.append({
            "name": p["name"],
            "lat": p["lat"],
            "lon": p["lon"],
            "category": cat,
            "distance_km": p.get("distance_km", 0),
            "color": COLORS.get(cat, COLORS["mixed"]),
            "radius": 125,
        })

    df = pd.DataFrame(rows)

    layer = pdk.Layer(
        "ScatterplotLayer",
        data=df,
        get_position="[lon, lat]",
        get_radius="radius",
        get_fill_color="color",
        pickable=True,
        auto_highlight=True,
    )

    view = pdk.ViewState(latitude=lat, longitude=lon, zoom=11.5, pitch=0)

    deck = pdk.Deck(
        map_style="https://basemaps.cartocdn.com/gl/dark-matter-gl-style/style.json",
        layers=[layer],
        initial_view_state=view,
        tooltip={"text": "{name}\\n{category}\\n{distance_km} km away"},
    )

    st.pydeck_chart(deck, use_container_width=True)
