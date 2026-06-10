import streamlit as st

from components.ui import inject_css, hero, stat_card, safety_note, result_card, empty_box
from components.map_view import show_map
from logic.intent import detect_intent, place_mode
from logic.health import health_response
from services.location import geocode_city
from services.weather import fetch_weather
from services.places import get_places
from services.news import get_news
from services.history import save_history, read_history

try:
    from streamlit_js_eval import get_geolocation
except Exception:
    get_geolocation = None


st.set_page_config(
    page_title="CityAssist AI",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_css()
hero()

if "gps" not in st.session_state:
    st.session_state["gps"] = None

with st.sidebar:
    st.markdown("## 📍 Search location")
    city = st.text_input("City / area", value="Bengaluru", placeholder="Example: Bengaluru, Rajankunte")

    radius_km = st.slider("Radius", 2, 25, 12)
    radius_m = radius_km * 1000

    st.markdown("### 📡 Better nearby results")
    st.caption("Optional. Browser will ask location permission.")

    if get_geolocation is not None:
        if st.button("Detect my location"):
            loc = get_geolocation()
            if isinstance(loc, dict) and loc.get("coords"):
                st.session_state["gps"] = {
                    "lat": loc["coords"].get("latitude"),
                    "lon": loc["coords"].get("longitude"),
                }
                st.success("Location captured. Turn on the switch below.")
            else:
                st.warning("Location not captured. Allow permission in browser and click again.")
    else:
        st.caption("Location package not available. City search still works.")

    use_gps = st.toggle(
        "Use detected location",
        value=bool(st.session_state["gps"]),
        disabled=not bool(st.session_state["gps"]),
    )

    safety_note()

city_info = geocode_city(city)

if use_gps and st.session_state["gps"]:
    lat = st.session_state["gps"]["lat"]
    lon = st.session_state["gps"]["lon"]
    area_label = "Your detected location"
    location_source = "GPS"
else:
    if not city_info:
        st.error("City not found. Try Bengaluru, Rajankunte, Mumbai, Delhi, or Chennai.")
        st.stop()
    lat = city_info["lat"]
    lon = city_info["lon"]
    area_label = city_info["label"]
    location_source = "City search"

weather = fetch_weather(lat, lon)

c1, c2, c3 = st.columns(3)
with c1:
    if weather:
        stat_card("Weather", f"{weather['temp']}°C", f"{weather['condition']} • wind {weather['wind']} km/h")
    else:
        stat_card("Weather", "Offline", "Weather API skipped/failed. App still works.")
with c2:
    stat_card("Area", area_label, f"{radius_km} km radius • {location_source}")
with c3:
    if weather and weather["rainy"]:
        stat_card("Plan vibe", "Indoor first", "Weather is acting like a villain.")
    else:
        stat_card("Plan vibe", "Go explore", "But still look outside once, hero.")

st.markdown("## Ask CityAssist")
query = st.text_input(
    "Type what you need",
    value="",
    placeholder="cafes nearby / restaurants / clinics / fun places / I have fever and cough",
)

b1, b2, b3, b4, b5 = st.columns(5)
with b1:
    if st.button("☕ Cafes"):
        query = "cafes nearby"
with b2:
    if st.button("🍽 Food"):
        query = "restaurants nearby"
with b3:
    if st.button("🏥 Clinics"):
        query = "clinics nearby"
with b4:
    if st.button("🎡 Fun"):
        query = "fun places nearby"
with b5:
    if st.button("🩺 Health"):
        query = "I have fever and cough"

main, side = st.columns([2.65, 1.05])

with main:
    if query.strip():
        intent = detect_intent(query)
        mode = place_mode(intent, query, weather)

        st.markdown(
            f"""
            <div class="detect-box">
                <span class="tag">Need: {intent.title()}</span>
                <span class="tag tag2">Showing: {mode.title()}</span>
                <span class="tiny">Fast fallback is enabled, so this app does not die when a free API sleeps.</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if intent == "health":
            h = health_response(query)
            st.markdown("### 🩺 Safe health support")
            hc1, hc2 = st.columns(2)
            with hc1:
                st.markdown(
                    f"""
                    <div class="health-box">
                    <b>Likely support type</b><br>{h['category']}<br><br>
                    <b>Recommended professional</b><br>{h['doctor']}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                st.markdown("**General awareness**")
                for item in h["care"]:
                    st.markdown(f"- {item}")
            with hc2:
                st.markdown("**Food / nutrition awareness**")
                for item in h["nutrition"]:
                    st.markdown(f"- {item}")
                st.markdown("**Warning signs**")
                for item in h["warnings"]:
                    st.markdown(f"- {item}")
            st.warning("No medicine prescription is shown. Consult a qualified doctor for diagnosis or treatment.")

        with st.spinner("Getting places..."):
            result = get_places(
                lat=lat,
                lon=lon,
                mode=mode,
                city=city,
                radius_m=radius_m,
                limit=18,
            )

        places = result["places"]
        save_history(city, query, intent, len(places), result["source"])

        if places:
            st.markdown("### 🗺 Map")
            show_map(places, lat, lon)

            st.markdown(f"### Results ({len(places)})")
            st.caption(f"Data source: {result['source']}")
            for p in places:
                result_card(p)
        else:
            empty_box(query, city)

        with st.expander("Why these results?"):
            st.write(result.get("debug", "No debug info."))
            st.write({"intent": intent, "mode": mode, "lat": lat, "lon": lon, "radius_m": radius_m})

    else:
        st.markdown(
            """
            <div class="start-box">
            <b>Start with one normal sentence.</b><br>
            Try “cafes nearby”, “clinics nearby”, “fun places”, or “I have fever and cough”.<br><br>
            This version has a fallback place database, so you should see map + results even when free APIs fail.
            </div>
            """,
            unsafe_allow_html=True,
        )
        preview = get_places(lat, lon, "mixed", city, radius_m, limit=10)
        if preview["places"]:
            st.markdown("### Preview around selected area")
            show_map(preview["places"], lat, lon)

with side:
    st.markdown("## 📰 City pulse")
    news = get_news(city, limit=5)
    if news:
        for item in news:
            with st.expander(item["title"][:80]):
                st.caption(item.get("source", "News"))
                st.caption(item.get("date", ""))
                if item.get("url"):
                    st.link_button("Read", item["url"])
    else:
        st.markdown('<div class="mini-box">News API is quiet. The app still works.</div>', unsafe_allow_html=True)

    st.markdown("## 🕘 Recent")
    history = read_history()
    if history.empty:
        st.caption("No searches yet.")
    else:
        st.dataframe(history.tail(5), use_container_width=True, hide_index=True)
