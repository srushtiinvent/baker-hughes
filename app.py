import streamlit as st
import pandas as pd
import time
from mock_data import get_mock_sensor_data

st.set_page_config(page_title="Smart Sentry Dashboard", layout="wide")
st.title("Smart Sentry: Phase-Aware Anomaly Detection")

# Sidebar controls
st.sidebar.header("Controls")
refresh_rate = st.sidebar.slider("Refresh Rate (seconds)", 1, 10, 2)

# Placeholders for UI components
phase_placeholder = st.empty()
status_placeholder = st.empty()
alert_placeholder = st.empty()
chart_placeholder = st.empty()
anomaly_score_placeholder = st.empty()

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
    df = pd.DataFrame([d["sensor_readings"] for d in sensor_history])
    chart_placeholder.line_chart(df)

    # Anomaly score gauge (simulated)
    anomaly_score = 0.1 if status == "normal" else 0.9
    anomaly_score_placeholder.progress(anomaly_score, text=f"Anomaly Score: {anomaly_score:.2f}")

    time.sleep(refresh_rate)
    st.experimental_rerun()
