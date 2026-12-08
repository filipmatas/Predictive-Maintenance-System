import streamlit as st
import joblib
import pandas as pd
import os
from datetime import datetime

# Configure the dashboard
st.set_page_config(
    page_title="Predictive Maintenance System",
    page_icon="⚙️",
    layout="wide"
)

# Load the trained machine learning model
model = joblib.load("models/failure_prediction_model.pkl")

# Dashboard title
st.title("Predictive Maintenance System")
st.write("Machine condition monitoring and failure prediction")

# Sidebar
st.sidebar.header("Machine Sensor Data")

# Sensor inputs
temperature = st.sidebar.slider("Temperature (°C)", 0, 150, 70)
vibration = st.sidebar.slider("Vibration", 0.0, 15.0, 2.5)
rpm = st.sidebar.slider("RPM", 500, 2500, 1500)
load = st.sidebar.slider("Load (%)", 0, 100, 65)
runtime = st.sidebar.slider("Runtime (hours)", 0, 10000, 2000)

# Display sensor values
st.subheader("Current Machine Data")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Temperature", f"{temperature} °C")
col2.metric("Vibration", vibration)
col3.metric("RPM", rpm)
col4.metric("Load", f"{load} %")
col5.metric("Runtime", f"{runtime} h")

# Prepare sensor data for prediction
sensor_data = pd.DataFrame({
    "temperature": [temperature],
    "vibration": [vibration],
    "rpm": [rpm],
    "load": [load],
    "runtime": [runtime]
})

# Predict machine failure
prediction = model.predict(sensor_data)

# Calculate failure probability
failure_probability = model.predict_proba(sensor_data)[0][1]

# Display prediction
st.subheader("Machine Health Prediction")

if prediction[0] == 1:
    st.error("WARNING: Machine failure predicted!")
else:
    st.success("Machine condition: NORMAL")

# Display failure probability
st.subheader("Failure Risk")

st.progress(float(failure_probability))

st.metric(
    "Failure Probability",
    f"{failure_probability * 100:.2f}%"
)

# Set the history file path
history_file = "data/prediction_history.csv"

# Save prediction only when the button is clicked
if st.button("Save Prediction to History"):

    history_record = pd.DataFrame({
        "timestamp": [datetime.now()],
        "temperature": [temperature],
        "vibration": [vibration],
        "rpm": [rpm],
        "load": [load],
        "runtime": [runtime],
        "failure_probability": [failure_probability]
    })

    if os.path.exists(history_file):
        history = pd.read_csv(history_file)
        history = pd.concat(
            [history, history_record],
            ignore_index=True
        )
    else:
        history = history_record

    history.to_csv(history_file, index=False)
    st.success("Prediction saved successfully!")

if os.path.exists(history_file):
    history = pd.read_csv(history_file)
    st.dataframe(history, use_container_width=True)
else:
    st.info("No predictions saved yet.")

history.to_csv(history_file, index=False)

# Display machine condition
if failure_probability >= 0.7:
    st.error("HIGH RISK - Machine inspection recommended")
elif failure_probability >= 0.3:
    st.warning("MEDIUM RISK - Monitor machine condition")
else:
    st.success("LOW RISK - Machine operating normally")

# Display sensor charts
st.subheader("Machine Sensor Overview")

col1, col2 = st.columns(2)

with col1:
    st.write("Temperature")
    st.bar_chart({"Temperature (°C)": [temperature]})

with col2:
    st.write("Vibration")
    st.bar_chart({"Vibration": [vibration]})

col3, col4 = st.columns(2)

with col3:
    st.write("RPM")
    st.bar_chart({"RPM": [rpm]})

with col4:
    st.write("Load")
    st.bar_chart({"Load (%)": [load]})

st.subheader("Failure Risk Over Time")

st.line_chart(
    history,
    x="timestamp",
    y="failure_probability"
)