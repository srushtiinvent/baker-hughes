import streamlit as st
import time
import random
from mock_data import get_mock_sensor_data

st.set_page_config(page_title="Smart Sentry Dashboard", layout="wide")
st.title("Smart Sentry: Phase-Aware Anomaly Detection")

# Sidebar
st.sidebar.header("Controls")
refresh_rate = st.sidebar.slider("Refresh Rate (seconds)", 1, 10, 2)

# Main UI placeholders
phase_placeholder = st.empty()
status_placeholder = st.empty()
alert_placeholder = st.empty()
chart_placeholder = st.empty()

# Simulate live data
sensor_history = []

while True:
    data = get_mock_sensor_data()
    sensor_history.append(data)
    if len(sensor_history) > 50:
        sensor_history.pop(0)

    # Display current phase
    phase = data["current_phase"]
    phase_placeholder.markdown(f"### Current Phase: **{phase}**")

    # Status box
    status = data["status"]
    color = "#4CAF50" if status == "normal" else "#FF5252"
    status_placeholder.markdown(f"<div style='background-color:{color};padding:1em;border-radius:8px;color:white;font-size:1.2em;'>Status: {status.upper()}</div>", unsafe_allow_html=True)

    # Alert box
    if data["alert_message"]:
        alert_placeholder.error(f"ALERT: {data['alert_message']}")
    else:
        alert_placeholder.info("System Normal")

    # Live-updating charts
    import pandas as pd
    df = pd.DataFrame([d["sensor_readings"] for d in sensor_history])
    chart_placeholder.line_chart(df)

    time.sleep(refresh_rate)
    st.experimental_rerun()
