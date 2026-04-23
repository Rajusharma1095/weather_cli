"""
Display formatting for rendering API data to the console.
"""
from collections import defaultdict
from datetime import datetime
from utils import convert_unix_to_local_time, weather_emoji, wind_direction

def display_current_weather(weather_data):
    """Display current weather information in a formatted, user-friendly layout."""
    main_weather_metrics = weather_data["main"]
    weather_condition = weather_data["weather"][0]
    wind_information = weather_data["wind"]
    system_information = weather_data["sys"]
    timezone_offset_seconds = weather_data["timezone"]
    
    current_time = convert_unix_to_local_time(weather_data["dt"], timezone_offset_seconds)
    sunrise_time = convert_unix_to_local_time(system_information["sunrise"], timezone_offset_seconds)
    sunset_time = convert_unix_to_local_time(system_information["sunset"], timezone_offset_seconds)
    weather_icon = weather_emoji(weather_condition["id"])

    print(f"\n{'═' * 60}")
    print(f"  {weather_icon}  {weather_data['name']}, {system_information['country']}")
    print(f"  {current_time.strftime('%A, %d %B %Y at %H:%M')} (local time)")
    print(f"   Sunrise: {sunrise_time.strftime('%H:%M')}  •  Sunset: {sunset_time.strftime('%H:%M')}")
    print(f"{'─' * 60}")
    
    print(f"  Temperature   : {main_weather_metrics['temp']:.1f}°C")
    print(f"  Feels Like    : {main_weather_metrics['feels_like']:.1f}°C")
    print(f"  Range         : {main_weather_metrics['temp_min']:.1f}° to {main_weather_metrics['temp_max']:.1f}°C")
    print(f"  Condition     : {weather_condition['description'].capitalize()}")
    print(f"{'─' * 60}")
    
    print(f"  Humidity      : {main_weather_metrics['humidity']}%")
    print(f"  Pressure      : {main_weather_metrics['pressure']} hPa")
    
    wind_speed_kmh = wind_information['speed'] * 3.6
    wind_compass_direction = wind_direction(wind_information.get('deg', 0))
    print(f"  Wind          : {wind_speed_kmh:.1f} km/h from {wind_compass_direction}")
    
    visibility_kilometers = weather_data.get("visibility", 0) / 1000
    print(f"  Visibility    : {visibility_kilometers:.1f} km")
    
    cloud_coverage_percent = weather_data['clouds']['all']
    print(f"  Cloud Cover   : {cloud_coverage_percent}%")
    print(f"{'═' * 60}")
    
    feels_like_temperature = main_weather_metrics["feels_like"]
    if feels_like_temperature > 40:
        print(f"\n  ⚠️  HEAT ALERT: Feels like {feels_like_temperature:.1f}°C. Stay hydrated!")

def display_forecast(forecast_data):
    """Display 5-day weather forecast grouped by day."""
    daily_forecasts = defaultdict(list)
    timezone_offset_seconds = forecast_data["city"]["timezone"]
    
    for forecast_item in forecast_data["list"]:
        forecast_datetime = convert_unix_to_local_time(forecast_item["dt"], timezone_offset_seconds)
        date_key = forecast_datetime.strftime("%Y-%m-%d")
        daily_forecasts[date_key].append(forecast_item)
    
    city_name = forecast_data["city"]["name"]
    country_code = forecast_data["city"]["country"]
    print(f"\n{'═' * 60}")
    print(f"  5-DAY WEATHER FORECAST")
    print(f"  {city_name}, {country_code}")
    print(f"{'─' * 60}")
    
    for date_key, daily_items in list(daily_forecasts.items())[:5]:
        max_temperature = max(item["main"]["temp_max"] for item in daily_items)
        min_temperature = min(item["main"]["temp_min"] for item in daily_items)
        middle_item_index = len(daily_items) // 2
        middle_forecast_item = daily_items[middle_item_index]
        
        weather_condition_id = middle_forecast_item["weather"][0]["id"]
        daily_weather_icon = weather_emoji(weather_condition_id)
        
        precipitation_chances = [item.get("pop", 0) for item in daily_items]
        max_rainfall_probability = max(precipitation_chances, default=0)
        weather_description = middle_forecast_item["weather"][0]["description"]
        
        forecast_date = datetime.strptime(date_key, "%Y-%m-%d")
        day_name = forecast_date.strftime("%A")
        
        if max_rainfall_probability > 0.1:
            rainfall_info = f"  🌧️ {max_rainfall_probability * 100:.0f}% chance of rain"
        else:
            rainfall_info = ""
        
        print(f"  {daily_weather_icon}  {day_name:<12} {min_temperature:.0f}°C to {max_temperature:.0f}°C")
        print(f"     {weather_description.capitalize()}{rainfall_info}")

def display_air_quality(air_quality_data):
    """Display air quality information and pollutant concentrations."""
    aqi_description_map = {1: "Good", 2: "Fair", 3: "Moderate", 4: "Poor", 5: "Very Poor"}
    air_quality_index = air_quality_data["list"][0]["main"]["aqi"]
    pollutant_concentrations = air_quality_data["list"][0]["components"]
    
    aqi_label = aqi_description_map.get(air_quality_index, "Unknown")
    print(f"\n{'═' * 60}")
    print(f"  AIR QUALITY: {aqi_label} (AQI Level {air_quality_index}/5)")
    print(f"{'─' * 60}")
    
    print(f"  PM2.5  : {pollutant_concentrations.get('pm2_5', 0):.1f} μg/m³ (fine particles)")
    print(f"  PM10   : {pollutant_concentrations.get('pm10', 0):.1f} μg/m³ (coarse particles)")
    print(f"  CO     : {pollutant_concentrations.get('co', 0):.1f} μg/m³ (carbon monoxide)")
    print(f"  O₃     : {pollutant_concentrations.get('o3', 0):.1f} μg/m³ (ozone)")
    print(f"  NO₂    : {pollutant_concentrations.get('no2', 0):.1f} μg/m³ (nitrogen dioxide)")
    print(f"  SO₂    : {pollutant_concentrations.get('so2', 0):.1f} μg/m³ (sulfur dioxide)")
    print(f"{'═' * 60}")
