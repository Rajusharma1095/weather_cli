"""
File saving functions for persisting data.
"""
import json
from datetime import datetime

def save_to_file(city_name, current_weather, weather_forecast):
    """Save weather data to a JSON file for later reference or analysis."""
    safe_city_name = city_name.replace(' ', '_').lower()
    output_filename = f"weather_{safe_city_name}.json"
    
    data_to_save = {
        "city": city_name,
        "current_weather": current_weather,
        "forecast": weather_forecast,
        "saved_at": datetime.now().isoformat()
    }
    
    with open(output_filename, "w") as json_file:
        json.dump(data_to_save, json_file, indent=2)
    
    print(f"\n  💾 Weather data saved to {output_filename}")
