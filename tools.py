import requests


def get_weather(city):
    coords = {
        "bangalore": (12.97, 77.59),
        "london": (51.50, -0.12),
        "new york": (40.71, -74.00)
    }

    lat, lon = coords.get(city.lower(), (12.97, 77.59))

    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}&current_weather=true"
    )

    response = requests.get(url)
    data = response.json()

    return data.get("current_weather", {})


def get_flight_status(flight_number):
    # Mock API (for demo)
    return {
        "flight_number": flight_number,
        "status": "On Time",
        "departure": "10:30 AM",
        "arrival": "1:45 PM"
    }
