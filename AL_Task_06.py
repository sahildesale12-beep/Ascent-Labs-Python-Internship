"""Ascent Labs - Task 6: Live Weather Check

Fetches current weather for one or more cities from the free Open-Meteo API.
No API key or third-party Python package is required.
"""

import json
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
REQUEST_TIMEOUT = 12

WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    56: "Light freezing drizzle",
    57: "Dense freezing drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    66: "Light freezing rain",
    67: "Heavy freezing rain",
    71: "Slight snowfall",
    73: "Moderate snowfall",
    75: "Heavy snowfall",
    77: "Snow grains",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    85: "Slight snow showers",
    86: "Heavy snow showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    97: "Heavy thunderstorm",
    99: "Thunderstorm with heavy hail",
}


def get_json(url, params):
    """Send a GET request and return the decoded JSON response."""
    full_url = f"{url}?{urlencode(params)}"
    request = Request(
        full_url,
        headers={"User-Agent": "AscentLabsWeatherTask/1.0", "Accept": "application/json"},
    )
    with urlopen(request, timeout=REQUEST_TIMEOUT) as response:
        return json.loads(response.read().decode("utf-8"))


def find_city(city_name):
    """Look up a city name and return its location details."""
    data = get_json(GEOCODING_URL, {
        "name": city_name,
        "count": 1,
        "language": "en",
        "format": "json",
    })
    results = data.get("results") or []
    if not results:
        return None

    place = results[0]
    return {
        "name": place.get("name", city_name),
        "admin1": place.get("admin1", ""),
        "country": place.get("country", ""),
        "latitude": place["latitude"],
        "longitude": place["longitude"],
        "timezone": place.get("timezone", ""),
    }


def get_current_weather(latitude, longitude):
    """Fetch current weather measurements for the selected coordinates."""
    data = get_json(WEATHER_URL, {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "temperature_2m,relative_humidity_2m,apparent_temperature,"
            "is_day,precipitation,weather_code,wind_speed_10m"
        ),
        "temperature_unit": "celsius",
        "wind_speed_unit": "kmh",
        "timezone": "auto",
    })
    current = data.get("current")
    if not isinstance(current, dict):
        raise ValueError("The weather service did not return current conditions.")
    current["_timezone"] = data.get("timezone") or data.get("timezone_abbreviation")
    return current


def describe_weather(code):
    """Convert a WMO weather code into a short description."""
    try:
        return WEATHER_CODES.get(int(code), "Unknown conditions")
    except (TypeError, ValueError):
        return "Unknown conditions"


def format_location(location):
    """Create a readable city, region, country label."""
    parts = [location["name"], location["admin1"], location["country"]]
    return ", ".join(part for part in parts if part)


def fetch_city_weather(city_name):
    """Get a city's coordinates and current weather as one result."""
    location = find_city(city_name)
    if location is None:
        return None, f'Could not find "{city_name}". Check the spelling and try again.'

    current = get_current_weather(location["latitude"], location["longitude"])
    return {"location": location, "current": current}, None


def display_weather(result):
    """Display the current weather for one city."""
    location = result["location"]
    current = result["current"]
    label = format_location(location)

    print("\n" + "-" * 56)
    print(f"WEATHER FOR {label.upper()}")
    print("-" * 56)

    temperature = current.get("temperature_2m")
    feels_like = current.get("apparent_temperature")
    humidity = current.get("relative_humidity_2m")
    wind_speed = current.get("wind_speed_10m")
    precipitation = current.get("precipitation")
    weather_code = current.get("weather_code")
    time_reading = current.get("time", "Not available")
    timezone = current.get("_timezone") or location.get("timezone") or "local time"

    print(f"Condition       : {describe_weather(weather_code)}")
    print(f"Temperature     : {temperature if temperature is not None else 'N/A'} °C")
    print(f"Feels like      : {feels_like if feels_like is not None else 'N/A'} °C")
    print(f"Humidity        : {humidity if humidity is not None else 'N/A'} %")
    print(f"Wind speed      : {wind_speed if wind_speed is not None else 'N/A'} km/h")
    print(f"Precipitation   : {precipitation if precipitation is not None else 'N/A'} mm")
    print(f"Day / night     : {'Day' if current.get('is_day') == 1 else 'Night' if current.get('is_day') == 0 else 'N/A'}")
    print(f"Updated         : {time_reading} ({timezone})")
    print("-" * 56)


def compare_temperatures(results):
    """Show a compact temperature comparison for successful city lookups."""
    valid = [item for item in results if item["current"].get("temperature_2m") is not None]
    if len(valid) < 2:
        return

    print("\nTEMPERATURE COMPARISON")
    print("-" * 56)
    for item in sorted(valid, key=lambda value: value["current"]["temperature_2m"], reverse=True):
        city = format_location(item["location"])
        print(f"{city:<40} {item['current']['temperature_2m']:>6.1f} °C")
    print("-" * 56)


def check_cities(city_names):
    """Fetch and display weather for every city in the supplied list."""
    successful_results = []
    for city_name in city_names:
        print(f"\nChecking {city_name.strip()}...")
        try:
            result, error = fetch_city_weather(city_name.strip())
            if error:
                print(error)
                continue
            display_weather(result)
            successful_results.append(result)
        except HTTPError as error:
            print(f"The weather service returned HTTP error {error.code} for {city_name}.")
        except (URLError, TimeoutError) as error:
            print(f"Could not connect to the weather service for {city_name}: {error.reason if isinstance(error, URLError) else 'request timed out'}.")
        except (json.JSONDecodeError, UnicodeDecodeError):
            print(f"The weather service returned unreadable data for {city_name}.")
        except (KeyError, TypeError, ValueError) as error:
            print(f"Could not read weather information for {city_name}: {error}")

    compare_temperatures(successful_results)


def main():
    print("=" * 56)
    print("                 LIVE WEATHER CHECK")
    print("=" * 56)
    print("Get current weather from Open-Meteo. No API key is needed.")
    print("You can enter more than one city, separated by semicolons.")
    print("For example: Mumbai; Pune; Los Angeles, California")

    while True:
        city_text = input("\nEnter city name(s), or type 'quit' to exit: ").strip()
        if city_text.casefold() in {"quit", "q", "exit"}:
            print("Thanks for using Live Weather Check. Goodbye!")
            break

        city_names = [name.strip() for name in city_text.split(";") if name.strip()]
        if not city_names:
            print("Please enter at least one city name.")
            continue

        check_cities(city_names)


if __name__ == "__main__":
    main()
