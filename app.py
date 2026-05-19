import streamlit as st
import pandas as pd
import sqlite3
import joblib

# 1. Page Configuration
st.set_page_config(page_title="Smart Energy Dashboard", layout="wide")
st.title("☀️ Smart Energy & Traffic Monitoring Dashboard")
st.markdown("Predictive AI Pipeline for Local Solar Energy Yield (Koblenz, Germany)")

# 2. Load Data from SQLite
# @st.cache_data ensures the database isn't constantly re-queried every time you move a slider
@st.cache_data 
def load_data():
    conn = sqlite3.connect("energy_data.db")
    df = pd.read_sql("SELECT * FROM weather_forecast", conn)
    df['time'] = pd.to_datetime(df['time'])
    conn.close()
    return df

try:
    df = load_data()
except Exception as e:
    st.error(f"Could not load data. Did you run the Day 2 pipeline? Error: {e}")
    st.stop()

# 3. Data Visualization
st.header("📊 7-Day Local Weather Forecast")
st.write("Current API Data pulled from Open-Meteo and stored in local SQLite database.")

# Create a clean chart using Streamlit's native line_chart
# We set the 'time' column as the index so it displays correctly on the X-axis
chart_data = df.set_index('time')[['temperature_2m', 'cloudcover', 'direct_radiation']]
st.line_chart(chart_data)

st.divider()

# 4. Interactive AI Prediction
st.header("🤖 AI Solar Energy Predictor")
st.write("Adjust the sliders below to see how cloud cover and temperature affect solar radiation based on our Scikit-Learn model.")

# Create two columns for a clean UI
col1, col2 = st.columns(2)

with col1:
    # Sliders for user input
    temp_input = st.slider("Temperature (°C)", min_value=-10.0, max_value=40.0, value=15.0)
    cloud_input = st.slider("Cloud Cover (%)", min_value=0, max_value=100, value=50)

with col2:
    # Load the model and predict
    try:
        model = joblib.load("solar_model.joblib")
        
        # The model expects a 2D array for inputs: [[temperature, cloudcover]]
        prediction = model.predict([[temp_input, cloud_input]])[0]
        
        # Ensure prediction doesn't go below 0 (we can't have negative radiation)
        final_prediction = max(0, prediction)
        
        # Display the result as a massive metric number
        st.metric(label="Predicted Solar Radiation (W/m²)", value=f"{final_prediction:.2f}")
        st.write("*This value represents the potential energy generation yield.*")
    except FileNotFoundError:
        st.error("Model file 'solar_model.joblib' not found. Did you run the Day 3 script?")