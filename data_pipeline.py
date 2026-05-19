import requests
import pandas as pd
import sqlite3

def fetch_weather_data():
    LATITUDE = 50.3569
    LONGITUDE = 7.5890
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={LATITUDE}&longitude={LONGITUDE}"
        f"&hourly=temperature_2m,cloudcover,direct_radiation"
        f"&timezone=Europe%2FBerlin"
    )
    
    print("Fetching data from Open-Meteo...")
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return None

def process_and_store(raw_data):
    if not raw_data:
        print("No data to process.")
        return

    print("Data fetched. Cleaning and structuring with Pandas...")
    
    # 1. Convert the raw JSON 'hourly' dictionary into a Pandas DataFrame
    hourly_data = raw_data["hourly"]
    df = pd.DataFrame(hourly_data)

    # 2. Clean the data: Convert the 'time' column from strings to actual datetime objects
    df['time'] = pd.to_datetime(df['time'])

    # 3. Handle missing values: Drop any rows where data might be missing
    df.dropna(inplace=True)

    # 4. Connect to SQLite database (This creates the file automatically if it doesn't exist)
    db_name = "energy_data.db"
    print(f"Connecting to local database: {db_name}...")
    conn = sqlite3.connect(db_name)

    # 5. Save the DataFrame to an SQLite table named "weather_forecast"
    # We use if_exists='replace' so running the script updates our database with the freshest forecast.
    df.to_sql("weather_forecast", conn, if_exists="replace", index=False)
    
    # 6. Verify it worked by querying the database directly
    saved_rows = pd.read_sql("SELECT COUNT(*) FROM weather_forecast", conn).iloc[0, 0]
    print(f"Success! {saved_rows} rows of clean data saved to the 'weather_forecast' table in {db_name}.")
    
    conn.close()

if __name__ == "__main__":
    # This executes our pipeline in order
    data = fetch_weather_data()
    process_and_store(data)