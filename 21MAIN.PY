import requests

def get_weather():
 
    city_name = input("Enter city name: ").strip()
    
 
    geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"
    geo_params = {
        "name": city_name,
        "count": 1
    }
    
    try:
        geo_response = requests.get(geocoding_url, params=geo_params)
        geo_response.raise_for_status() 
        geo_data = geo_response.json()
        
        
        if "results" not in geo_data or not geo_data["results"]:
            print("City not found")
            return
            
       
        location = geo_data["results"][0]
        latitude = location["latitude"]
        longitude = location["longitude"]
        correct_city_name = location.get("name", city_name)
        
    except requests.RequestException:
        print("კავშირის შეცდომა Geocoding API-სთან.")
        return

   
    weather_url = "https://api.open-meteo.com/v1/forecast"
    weather_params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m",
        "timezone": "auto"
    }
    
    try:
        weather_response = requests.get(weather_url, params=weather_params)
        weather_response.raise_for_status()
        weather_data = weather_response.json()
        
        current_data = weather_data.get("current", {})
        
        
        temperature = current_data.get("temperature_2m")
        wind_speed = current_data.get("wind_speed_10m")
        time_str = current_data.get("time")
        
      
        print("\nსაბოლოო შედეგის მაგალითი")
        print(f"City: {correct_city_name}")
        print(f"Temperature: {temperature} °C")
        print(f"Wind Speed: {wind_speed} km/h")
        print(f"Time: {time_str}")
        
    except requests.RequestException:
        print("კავშირის შეცდომა Weather API-სთან.")


if _name_ == "_main_":
    get_weather()