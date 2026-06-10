import streamlit as st
from urllib.parse import quote_plus

def inject_css():
    st.markdown(
        """
        <style>
        .stApp {
            background:
                radial-gradient(circle at 10% 0%, rgba(14,165,233,.22), transparent 30%),
                radial-gradient(circle at 90% 0%, rgba(16,185,129,.17), transparent 28%),
                linear-gradient(135deg, #06111f, #0f172a 55%, #111827);
            color: #f8fafc;
        }
        .block-container { padding-top: 1.3rem; }
        section[data-testid="stSidebar"] {
            background: #06111f;
            border-right: 1px solid rgba(148,163,184,.25);
        }
        h1,h2,h3,h4,p,span,div,label { color: inherit; }
        .hero {
            padding: 28px;
            border-radius: 28px;
            background: linear-gradient(135deg, rgba(56,189,248,.24), rgba(34,197,94,.16)), #0b1220;
            border: 1px solid rgba(125,211,252,.25);
            box-shadow: 0 20px 55px rgba(0,0,0,.35);
            margin-bottom: 18px;
        }
        .hero h1 {
            margin: 0;
            font-size: 44px;
            letter-spacing: -1px;
            color: #ffffff;
        }
        .hero p {
            margin: 8px 0 0 0;
            color: #dbeafe;
            font-size: 16px;
        }
        .stat, .detect-box, .place, .start-box, .health-box, .safety, .empty, .mini-box {
            background: rgba(15,23,42,.94);
            border: 1px solid rgba(148,163,184,.25);
            box-shadow: 0 14px 38px rgba(0,0,0,.24);
            border-radius: 20px;
            padding: 16px;
        }
        .stat { min-height: 112px; }
        .stat-label {
            color: #93c5fd;
            font-size: 12px;
            font-weight: 900;
            text-transform: uppercase;
            letter-spacing: .08em;
        }
        .stat-value {
            color: #ffffff;
            font-size: 25px;
            font-weight: 900;
            margin-top: 6px;
            line-height: 1.12;
        }
        .stat-sub {
            color: #cbd5e1;
            font-size: 13px;
            margin-top: 7px;
        }
        .safety {
            margin-top: 22px;
            background: rgba(76,29,149,.25);
            border-color: rgba(167,139,250,.35);
            color: #ede9fe;
            font-size: 13px;
        }
        .detect-box { margin: 12px 0 16px 0; }
        .tag {
            display: inline-block;
            background: rgba(34,197,94,.18);
            color: #bbf7d0;
            border: 1px solid rgba(34,197,94,.38);
            border-radius: 999px;
            padding: 7px 12px;
            font-size: 13px;
            font-weight: 900;
            margin-right: 6px;
        }
        .tag2 {
            background: rgba(56,189,248,.18);
            color: #bae6fd;
            border-color: rgba(56,189,248,.38);
        }
        .tiny {
            display:block;
            color:#cbd5e1;
            font-size:13px;
            margin-top:8px;
        }
        .place { margin-bottom: 12px; }
        .place-title {
            color: #ffffff;
            font-size: 18px;
            font-weight: 900;
        }
        .place-meta {
            color: #cbd5e1;
            font-size: 13px;
            margin-top: 5px;
        }
        .dist {
            color: #86efac;
            font-weight: 900;
        }
        .health-box {
            background: rgba(8,47,73,.75);
            border-color: rgba(56,189,248,.35);
            margin-bottom: 12px;
        }
        .empty {
            background: rgba(67,20,7,.45);
            border-color: rgba(251,146,60,.45);
        }
        div[data-testid="stTextInput"] input {
            background: #020617;
            color: #ffffff;
            border: 1px solid rgba(148,163,184,.45);
            border-radius: 14px;
        }
        div[data-testid="stTextInput"] input::placeholder { color: #94a3b8; }
        div[data-testid="stButton"] button {
            background: linear-gradient(135deg, #0284c7, #059669);
            color: white;
            border: 0;
            border-radius: 14px;
            font-weight: 900;
        }
        div[data-testid="stLinkButton"] a {
            background: #020617;
            color: #e0f2fe;
            border: 1px solid rgba(125,211,252,.28);
            border-radius: 12px;
        }
        .stAlert { background: rgba(15,23,42,.92); }
        </style>
        """,
        unsafe_allow_html=True,
    )

def hero():
    st.markdown(
        """
        <div class="hero">
            <h1>🧭 CityAssist AI</h1>
            <p>Nearby food, clinics, chill spots, health awareness, weather, maps and city headlines — without calculator-project energy.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

def stat_card(label, value, sub):
    st.markdown(
        f"""
        <div class="stat">
            <div class="stat-label">{label}</div>
            <div class="stat-value">{value}</div>
            <div class="stat-sub">{sub}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

def safety_note():
    st.markdown(
        """
        <div class="safety">
            <b>Health safety</b><br>
            General awareness only. No diagnosis. No medicine prescription. No “trust me bro” healthcare.
        </div>
        """,
        unsafe_allow_html=True,
    )

def result_card(place):
    name = place["name"]
    category = place.get("category", "place").title()
    distance = place.get("distance_km", "N/A")
    address = place.get("address", "Address not listed")
    lat = place["lat"]
    lon = place["lon"]
    maps = f"https://www.google.com/maps/search/?api=1&query={quote_plus(name)}%20{lat},{lon}"

    st.markdown(
        f"""
        <div class="place">
            <div class="place-title">{name}</div>
            <div class="place-meta">Category: <b>{category}</b> • Distance: <span class="dist">{distance} km</span></div>
            <div class="place-meta">{address}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.link_button("Open in Google Maps", maps)

def empty_box(query, city):
    link = f"https://www.google.com/maps/search/{quote_plus(query + ' near ' + city)}"
    st.markdown(
        """
        <div class="empty">
        <b>No results came back.</b><br>
        This should be rare in V4 because fallback data is enabled. Try Bengaluru as city or increase radius.
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.link_button("Open search in Google Maps", link)
