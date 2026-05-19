import requests
import json

def fetch_weather_data():
    # Coordinates for Koblenz, Rhineland-Palatinate, Germany
    LATITUDE = 50.3569
    LONGITUDE = 7.5890
    
    # Open-Meteo API URL
    # We are requesting hourly data for temperature, cloud cover, and direct solar radiation
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={LATITUDE}&longitude={LONGITUDE}"
        f"&hourly=temperature_2m,cloudcover,direct_radiation"
        f"&timezone=Europe%2FBerlin"
    )
    
    print(f"Fetching data from Open-Meteo for Koblenz...\n")
    
    try:
        response = requests.get(url)
        response.raise_for_status() # Raises an error for bad HTTP status codes
        
        raw_data = response.json()
        
        # Print the first 5 hours of data to verify it works without flooding the console
        print("Successfully fetched data! Here is a sample of the hourly structure:\n")
        
        sample_output = {
            "time": raw_data["hourly"]["time"][:5],
            "temperature_2m": raw_data["hourly"]["temperature_2m"][:5],
            "cloudcover": raw_data["hourly"]["cloudcover"][:5],
            "direct_radiation": raw_data["hourly"]["direct_radiation"][:5]
        }
        
        print(json.dumps(sample_output, indent=4))
        return raw_data
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return None

if __name__ == "__main__":
    fetch_weather_data()