from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import os
from datetime import datetime, timedelta
import random

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__, 
            static_folder='static',
            template_folder='static')

# Mock weather data for different cities
MOCK_WEATHER_DATA = {
    'london': {
        'temp': 15,
        'temp_min': 12,
        'temp_max': 18,
        'description': 'Cloudy',
        'icon': '04d',
        'humidity': 72,
        'wind_speed': 4.2,
        'city': 'London',
        'country': 'GB'
    },
    'paris': {
        'temp': 18,
        'temp_min': 15,
        'temp_max': 21,
        'description': 'Partly Cloudy',
        'icon': '02d',
        'humidity': 65,
        'wind_speed': 3.8,
        'city': 'Paris',
        'country': 'FR'
    },
    'new york': {
        'temp': 22,
        'temp_min': 19,
        'temp_max': 25,
        'description': 'Sunny',
        'icon': '01d',
        'humidity': 58,
        'wind_speed': 5.1,
        'city': 'New York',
        'country': 'US'
    },
    'tokyo': {
        'temp': 20,
        'temp_min': 17,
        'temp_max': 23,
        'description': 'Clear',
        'icon': '01n',
        'humidity': 55,
        'wind_speed': 2.5,
        'city': 'Tokyo',
        'country': 'JP'
    },
    'sydney': {
        'temp': 25,
        'temp_min': 22,
        'temp_max': 28,
        'description': 'Sunny',
        'icon': '01d',
        'humidity': 48,
        'wind_speed': 6.3,
        'city': 'Sydney',
        'country': 'AU'
    },
    'dubai': {
        'temp': 38,
        'temp_min': 35,
        'temp_max': 41,
        'description': 'Hot and Sunny',
        'icon': '01d',
        'humidity': 32,
        'wind_speed': 4.7,
        'city': 'Dubai',
        'country': 'AE'
    },
    'toronto': {
        'temp': 12,
        'temp_min': 9,
        'temp_max': 15,
        'description': 'Rainy',
        'icon': '09d',
        'humidity': 85,
        'wind_speed': 7.2,
        'city': 'Toronto',
        'country': 'CA'
    }
}

# Weather icons for forecast variety
FORECAST_ICONS = ['01d', '02d', '03d', '04d', '09d', '10d', '13d', '50d']
WEATHER_CONDITIONS = ['Clear', 'Sunny', 'Cloudy', 'Partly Cloudy', 'Rainy', 'Light Rain', 'Overcast', 'Foggy']

@app.route('/')
def index():
    """Serve the main weather app page."""
    return render_template('index.html')

@app.route('/api/weather', methods=['POST'])
def get_weather():
    """
    Get current weather and 5-day forecast for a city (MOCK DATA).
    Expected JSON: {"city": "London"}
    Returns: {
        "current": {
            "temp": 20,
            "temp_min": 18,
            "temp_max": 22,
            "description": "cloudy",
            "icon": "04d",
            "humidity": 65,
            "wind_speed": 5.5,
            "city": "London",
            "country": "GB"
        },
        "forecast": [
            {"date": "2026-04-22", "temp_min": 18, "temp_max": 22, "icon": "04d", "description": "cloudy"},
            ...
        ]
    }
    """
    try:
        data = request.get_json()
        city = data.get('city', '').strip()
        
        if not city:
            return jsonify({'error': 'City name is required'}), 400
        
        # Look for city in mock data (case-insensitive)
        city_lower = city.lower()
        current_weather = None
        
        # Check exact match or partial match
        for city_key, weather_data in MOCK_WEATHER_DATA.items():
            if city_key.startswith(city_lower) or city_lower in city_key:
                current_weather = weather_data.copy()
                break
        
        # If not found, return error
        if not current_weather:
            return jsonify({'error': f'City "{city}" not found in our mock database. Try: London, Paris, New York, Tokyo, Sydney, Dubai, or Toronto'}), 404
        
        # Generate 5-day forecast with some variation
        forecast = []
        base_temp = current_weather['temp']
        
        for i in range(1, 6):
            forecast_date = (datetime.now() + timedelta(days=i)).strftime('%Y-%m-%d')
            temp_variation = random.randint(-5, 5)
            
            forecast_item = {
                'date': forecast_date,
                'temp_min': base_temp + temp_variation - 3,
                'temp_max': base_temp + temp_variation + 3,
                'icon': random.choice(FORECAST_ICONS),
                'description': random.choice(WEATHER_CONDITIONS)
            }
            forecast.append(forecast_item)
        
        return jsonify({
            'current': current_weather,
            'forecast': forecast
        }), 200
    
    except Exception as e:
        import traceback
        print(f'Exception: {e}')
        print(traceback.format_exc())
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

if __name__ == '__main__':
    print('Weather App using MOCK DATA (no API key needed)')
    print('Try searching for: London, Paris, New York, Tokyo, Sydney, Dubai, Toronto')
    app.run(debug=True, host='localhost', port=5000)
