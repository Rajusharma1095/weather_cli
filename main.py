"""
Main application entry point.
"""
import json
import requests
import sys

from api import get_current, get_forecast, get_air_quality
from display import display_current_weather, display_forecast, display_air_quality
from storage import save_to_file

def main():
    """Main application loop."""
    print("=" * 60)
    print("  ☀️  ADVANCED WEATHER APPLICATION")
    print("=" * 60)
    print("  Powered by OpenWeatherMap API")
    print("  Get current weather, 5-day forecast, and air quality data")
    print("=" * 60)
    
    while True:
        try:
            user_input = input("\nEnter city name (or 'quit' to exit): ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n  Goodbye! ☀️ Have a great day!\n")
            break
            
        if user_input.lower() == "quit":
            print("\n  Goodbye! ☀️ Have a great day!\n")
            break
        
        if not user_input:
            print("  ❌ Please enter a valid city name.")
            continue
        
        try:
            print("\n  📡 Fetching weather data from OpenWeatherMap...")
            
            current_weather = get_current(user_input)
            weather_forecast = get_forecast(user_input)
            
            city_latitude = current_weather["coord"]["lat"]
            city_longitude = current_weather["coord"]["lon"]
            
            air_quality = get_air_quality(city_latitude, city_longitude)
            
            display_current_weather(current_weather)
            display_forecast(weather_forecast)
            display_air_quality(air_quality)
            
            save_response = input("\n  Save weather data to JSON file? (yes/no): ").strip().lower()
            if save_response in ["yes", "y"]:
                save_to_file(current_weather["name"], current_weather, weather_forecast)
        
        except requests.exceptions.ConnectionError:
            print("  ❌ No internet connection. Please check your network.")
        except requests.exceptions.HTTPError as http_error:
            error_message = str(http_error)
            if "404" in error_message:
                print(f"  ❌ City '{user_input}' not found. Please check the spelling.")
            elif "401" in error_message:
                print("  ❌ Invalid API key. Please check your OpenWeatherMap API key.")
            else:
                print(f"  ❌ HTTP Error: {http_error}")
        except requests.exceptions.Timeout:
            print("  ❌ Request timeout. OpenWeatherMap server is not responding. Try again.")
        except json.JSONDecodeError:
            print("  ❌ Error parsing weather data. Please try again.")
        except KeyError as key_error:
            print(f"  ❌ Unexpected data format from API. Missing key: {key_error}")
        except Exception as unexpected_error:
            print(f"  ❌ Unexpected error occurred: {unexpected_error}")
            print("  Please try again or contact support if the issue persists.")

if __name__ == "__main__":
    main()
