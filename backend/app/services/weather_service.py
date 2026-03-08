import random
from typing import Dict, Any

class WeatherService:
    @staticmethod
    def get_current_weather(lat: float = 0.0, lon: float = 0.0) -> Dict[str, Any]:
        """
        Simulates fetching weather data based on randomness (since we don't have an API key yet)
        """
        conditions = ["Sunny", "Cloudy", "Rain", "Clear"]
        
        # Random simulation
        temp = random.randint(15, 28)
        condition = random.choice(conditions)
        
        return {
            "temp": temp,
            "condition": condition,
            "location": "Istanbul, TR", # Mock location
            "message": WeatherService._get_message(temp, condition)
        }

    @staticmethod
    def _get_message(temp: int, condition: str) -> str:
        if condition == "Rain":
            return "Don't forget your umbrella!"
        elif temp < 15:
            return "It's a bit chilly, grab a jacket."
        elif temp > 25:
            return "Stay cool and hydrated."
        else:
            return "Perfect weather for light layers."
