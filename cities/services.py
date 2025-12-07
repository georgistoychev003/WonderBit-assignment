import requests
from datetime import datetime
from django.conf import settings
from django.utils.dateparse import parse_date
from typing import Dict, Optional


class WeatherService:

    def __init__(self):
        self.api_key = settings.WEATHER_API_KEY
        self.base_url = settings.WEATHER_API_BASE_URL

    def get_weather(self, city_name: str, date: Optional[str] = None) -> Dict:
        if date:
            parsed_date = parse_date(date)
            if not parsed_date:
                raise ValueError(f"Invalid date format: {date}. Expected YYYY-MM-DD")

            endpoint = f"{self.base_url}/history.json"
            params = {
                'key': self.api_key,
                'q': city_name,
                'dt': date,
            }
        else:
            endpoint = f"{self.base_url}/current.json"
            params = {
                'key': self.api_key,
                'q': city_name,
            }

        if not self.api_key:
            raise ValueError(
                "WEATHER_API_KEY is not configured. Please set it in your environment variables."
            )

        try:
            response = requests.get(endpoint, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()

            return self._format_weather_response(data, city_name, date)
        except requests.exceptions.HTTPError as e:
            if response.status_code == 401:
                raise ValueError("Invalid Weather API key. Please check your WEATHER_API_KEY.")
            elif response.status_code == 400:
                error_data = response.json() if response.content else {}
                error_msg = error_data.get('error', {}).get('message', 'Bad request to weather API')
                raise ValueError(f"Weather API error: {error_msg}")
            else:
                raise ValueError(f"Weather API request failed with status {response.status_code}: {str(e)}")
        except requests.exceptions.RequestException as e:
            raise ValueError(f"Failed to connect to weather API: {str(e)}")

    def _format_weather_response(self, data: Dict, city_name: str, date: Optional[str]) -> Dict:
        if 'forecast' in data and 'forecastday' in data['forecast']:
            forecast_day = data['forecast']['forecastday'][0]
            day_data = forecast_day['day']
            return {
                'city_name': city_name,
                'date': date,
                'temperature_c': day_data.get('avgtemp_c'),
                'temperature_f': day_data.get('avgtemp_f'),
                'condition': day_data.get('condition', {}).get('text'),
                'humidity': day_data.get('avghumidity'),
                'wind_kph': day_data.get('maxwind_kph'),
                'description': day_data.get('condition', {}).get('text'),
            }
        else:
            current = data.get('current', {})
            return {
                'city_name': city_name,
                'date': date or datetime.now().strftime('%Y-%m-%d'),
                'temperature_c': current.get('temp_c'),
                'temperature_f': current.get('temp_f'),
                'condition': current.get('condition', {}).get('text'),
                'humidity': current.get('humidity'),
                'wind_kph': current.get('wind_kph'),
                'description': current.get('condition', {}).get('text'),
            }


