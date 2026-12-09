import sys
from urllib.parse import quote_plus
import requests
from colorama import Fore, init

# Initialize colorama for cross-platform terminal coloring
init(autoreset=True)


def main():
    city = input("Enter a city name: ").strip()
    if not city:
        sys.exit("City name cannot be empty.")

    # 1. Fetch data
    weather_data = fetch_weather(city)
    if not weather_data:
        sys.exit("Could not retrieve weather data. Please check your city name.")

    # 2. Parse core statistics
    parsed = parse_weather(weather_data)
    if parsed is None:
        sys.exit("Could not parse weather data from the server response.")
    temp, condition = parsed

    # 3. Generate adaptive packing list
    packing_tips = generate_packing_list(temp, condition)

    # 4. Display visual dashboard
    display_dashboard(city, temp, condition, packing_tips)


def fetch_weather(city: str) -> dict | None:
    """Fetches real-time JSON weather data for a specific city from wttr.in."""
    try:
        formatted_city = quote_plus(city)
        response = requests.get(
            f"https://wttr.in/{formatted_city}?format=j1", timeout=5
        )

        if response.status_code == 200:
            if "Unknown location" in response.text:
                return None
            return response.json()

    except (requests.RequestException, ValueError):
        return None
    return None


def parse_weather(data: dict) -> tuple[float, str] | None:
    """Extracts temperature (Celsius) and weather condition from the JSON payload."""
    try:
        current = data["current_condition"][0]
        temp_c = float(current["temp_C"])
        condition = current["weatherDesc"][0]["value"].lower()
        return temp_c, condition
    except (KeyError, IndexError, ValueError, TypeError):
        return None


def generate_packing_list(temp: float, condition: str) -> list[str]:
    """Generates clothing and gear recommendations based on weather constraints."""
    items = ["ID and Wallet", "Phone Charger"]

    # Check thermal constraints
    if temp < 10:
        items.extend(["Heavy Winter Coat", "Gloves", "Beanie"])
    elif 10 <= temp < 20:
        items.extend(["Light Jacket or Sweater", "Long Pants"])
    else:
        items.extend(["T-Shirt", "Shorts or Sunglasses"])

    # Check atmospheric constraints
    if "rain" in condition or "shower" in condition or "drizzle" in condition:
        items.extend(["Umbrella", "Waterproof Boots"])
    if "snow" in condition:
        items.extend(["Insulated Boots", "Thermal Scarf"])

    return items


def display_dashboard(
    city: str, temp: float, condition: str, packing_tips: list[str]
) -> None:
    """Prints a styled ASCII dashboard using dynamic terminal colors."""
    theme = Fore.CYAN if temp < 15 else Fore.YELLOW
    if "rain" in condition:
        theme = Fore.BLUE

    print("\n" + theme + "=" * 45)
    print(theme + f"      WEATHER & PACKING ASSISTANT: {city.upper()} ")
    print(theme + "=" * 45)
    print(f"Current Temperature : {Fore.WHITE}{temp}°C")
    print(f"Atmospheric Context : {Fore.WHITE}{condition.title()}")
    print(theme + "-" * 45)
    print(Fore.GREEN + "RECOMMENDED PACKING LIST:")
    for item in packing_tips:
        print(f" [ ] {item}")
    print(theme + "=" * 45 + "\n")


if __name__ == "__main__":
    main()
