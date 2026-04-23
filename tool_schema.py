tools = [
    {
        "name": "get_weather",
        "description": "Get current weather for a city (location)",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "City name (e.g., Bangalore, London)"
                }
            },
            "required": ["city"]
        }
    },
    {
        "name": "get_flight_status",
        "description": "Get status of a flight",
        "parameters": {
            "type": "object",
            "properties": {
                "flight_number": {
                    "type": "string",
                    "description": "Flight number like AI202"
                }
            },
            "required": ["flight_number"]
        }
    }
]
