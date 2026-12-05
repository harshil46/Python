import csv
import requests

def analyze_forecast():
    hottest_city = ""
    hottest_date = ""
    max_temp = -float('inf')
    
    city_rain = {}
    
    with open('gujarat_forecast.csv', 'r', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            city = row['city']
            date = row['date']
            temp = float(row['temp_max_c'])
            rain = float(row['rain_mm'])
            
            if temp > max_temp:
                max_temp = temp
                hottest_city = city
                hottest_date = date
                
            city_rain[city] = city_rain.get(city, 0.0) + rain
            
    rainiest_city = max(city_rain, key=city_rain.get)
    
    print(f"Hottest city-day: {hottest_city} on {hottest_date} with {max_temp}°C")
    print(f"City with most total rain: {rainiest_city} ({city_rain[rainiest_city]:.1f} mm)")

def fetch_forecast(lat, lon, base_url='https://api.open-meteo.com/v1/forecast'):
    """Fetches forecast with timeout and error handling."""
    params = {
        'latitude': lat,
        'longitude': lon,
        'current_weather': 'true',
        'timezone': 'Asia/Kolkata'
    }
    
    try:
        response = requests.get(base_url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Failed to fetch weather data: {e}")
        return None

if __name__ == '__main__':
    print("--- Analysis ---")
    analyze_forecast()
    
    print("\n--- Testing fetch_forecast ---")
    print("Valid call (Bhuj):")
    valid_data = fetch_forecast(23.25, 69.67)
    if valid_data:
        print(f"Success! Current Temp: {valid_data.get('current_weather', {}).get('temperature')}°C")
    
    print("\nUnreachable call:")
    fetch_forecast(23.25, 69.67, base_url='http://unreachable.invalid.domain/v1/forecast')