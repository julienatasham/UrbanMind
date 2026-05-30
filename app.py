import streamlit as st
import pandas as pd
import time
from datetime import datetime

from engine.city_model import CityModel

# ----------------------------
# CONFIG
# ----------------------------
st.set_page_config(
    page_title="UrbanMind | Nairobi Traffic Intelligence",
    layout="wide"
)

model = CityModel()

# ----------------------------
# CLEAN HEADER
# ----------------------------
st.title("UrbanMind Traffic Intelligence System")
st.caption("Nairobi City Traffic Simulation & Road Network Analytics")

st.divider()

# ----------------------------
# SIDEBAR CONTROLS
# ----------------------------
with st.sidebar:
    st.header("Simulation Controls")

    hour = st.slider("Hour of Day", 0, 23, datetime.now().hour)
    weather = st.selectbox(
        "Weather Condition",
        ["clear", "drizzle", "rain", "heavy_rain"]
    )

    live_mode = st.toggle("Live Simulation Mode")

# ----------------------------
# CORE DATA FETCH
# ----------------------------
def get_data(h):
    return model.predict(h, weather)

# ----------------------------
# MAIN RENDER FUNCTION
# ----------------------------
def render(data):

    # ------------------------
    # TOP METRICS
    # ------------------------
    col1, col2, col3 = st.columns(3)

    col1.metric("City Congestion Index", f"{data['city_score']:.2f}")
    col2.metric("Traffic State", data["state"])
    col3.metric("Weather", data["weather"])

    st.divider()

    # ------------------------
    # ROAD NETWORK VIEW
    # ------------------------
    st.subheader("Road Network Congestion Analysis")

    df = pd.DataFrame(
        list(data["roads"].items()),
        columns=["Road", "Congestion"]
    ).sort_values("Congestion", ascending=False)

    st.bar_chart(df.set_index("Road"))

    st.divider()

    # ------------------------
    # SYSTEM INTERPRETATION
    # ------------------------
    st.subheader("System Status Report")

    if data["city_score"] >= 0.8:
        st.error("High congestion detected across Nairobi arterial routes.")
    elif data["city_score"] >= 0.55:
        st.warning("Moderate congestion detected in key corridors.")
    else:
        st.success("Traffic flow remains stable across the network.")

    # ------------------------
    # KEY CORRIDORS
    # ------------------------
    st.subheader("Key Corridor Breakdown")

    key_roads = ["Waiyaki Way", "Uhuru Highway", "Thika Road", "Mombasa Road"]

    for road in key_roads:
        if road in data["roads"]:
            st.write(f"**{road}**: {data['roads'][road]}")

    # ------------------------
    # FOOTER
    # ------------------------
    st.caption(f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

# ----------------------------
# LIVE MODE
# ----------------------------
if live_mode:
    placeholder = st.empty()

    for h in range(24):
        data = get_data(h)

        with placeholder.container():
            render(data)

        time.sleep(0.8)
else:
    data = get_data(hour)
    render(data)