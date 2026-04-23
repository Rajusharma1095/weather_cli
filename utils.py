"""
Utility Functions for Data Formatting and Conversion.
"""
from datetime import datetime, timezone

def wind_direction(degrees):
    """Convert wind direction in degrees (0-360) into a compass direction."""
    dirs = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
    return dirs[round(degrees / 45) % 8]

def uv_label(uv):
    """Return a descriptive label for UV index."""
    if uv <= 2:  return "Low (safe)"
    if uv <= 5:  return "Moderate"
    if uv <= 7:  return "High - use sunscreen"
    if uv <= 10: return "Very High - stay inside midday"
    return "Extreme - avoid going out"

def weather_emoji(condition_id):
    """Return an emoji based on weather condition ID."""
    if condition_id < 300: return "⛈"
    if condition_id < 400: return "🌦"
    if condition_id < 511: return "🌧"
    if condition_id < 600: return "🌨"
    if condition_id < 700: return "❄️"
    if condition_id < 800: return "🌫️"
    if condition_id == 800: return "☀️"
    if condition_id <= 802: return "⛅"
    return "☁️"

def convert_unix_to_local_time(unix_ts, offset_sec):
    """Convert Unix timestamp into a local datetime object."""
    return datetime.fromtimestamp(unix_ts + offset_sec, tz=timezone.utc)
