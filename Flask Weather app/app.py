from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import requests
import os
from datetime import datetime, timedelta

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__, 
            static_folder='static',
            template_folder='static')

OPENWEATHERMAP_API_KEY = os.getenv('OPENWEATHERMAP_API_KEY')
BASE_URL = 'https://api.openweathermap.org/data/2.5'

@app.route('/')
def index():
    """Serve the main weather app page."""
    return render_template('index.html')

@app.route('/api/weather', methods=['POST'])
def get_weather():
    """
    Get current weather and 5-day forecast for a city from OpenWeatherMap API.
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
        
        # Fetch current weather from OpenWeatherMap API
        current_weather_url = f'{BASE_URL}/weather'
        params = {
            'q': city,
            'appid': OPENWEATHERMAP_API_KEY,
            'units': 'metric'
        }
        
        current_response = requests.get(current_weather_url, params=params, timeout=5)
        
        if current_response.status_code == 404:
            return jsonify({'error': f'City "{city}" not found'}), 404
        elif current_response.status_code != 200:
            error_data = current_response.json()
            error_msg = error_data.get('message', 'Unknown error')
            print(f'OpenWeatherMap Error ({current_response.status_code}): {error_msg}')
            return jsonify({'error': f'Weather API error: {error_msg}'}), 500
        
        current_data = current_response.json()
        
        # Fetch 5-day forecast from OpenWeatherMap API
        forecast_url = f'{BASE_URL}/forecast'
        forecast_response = requests.get(forecast_url, params=params, timeout=5)
        forecast_data = forecast_response.json()
        
        # Process current weather
        current_weather = {
            'temp': current_data['main']['temp'],
            'temp_min': current_data['main']['temp_min'],
            'temp_max': current_data['main']['temp_max'],
            'description': current_data['weather'][0]['main'],
            'icon': current_data['weather'][0]['icon'],
            'humidity': current_data['main']['humidity'],
            'wind_speed': current_data['wind']['speed'],
            'city': current_data['name'],
            'country': current_data['sys']['country']
        }
        
        # Process 5-day forecast (group by day, get one entry per day)
        forecast_list = forecast_data['list']
        daily_forecasts = {}
        
        for item in forecast_list:
            # Extract date only (YYYY-MM-DD)
            date = item['dt_txt'].split(' ')[0]
            
            if date not in daily_forecasts:
                daily_forecasts[date] = {
                    'date': date,
                    'temps': [],
                    'icon': item['weather'][0]['icon'],
                    'description': item['weather'][0]['main']
                }
            
            daily_forecasts[date]['temps'].append(item['main']['temp'])
        
        # Convert to list and calculate min/max for each day
        forecast = []
        for date in sorted(daily_forecasts.keys())[:5]:
            day_data = daily_forecasts[date]
            forecast.append({
                'date': date,
                'temp_min': round(min(day_data['temps']), 1),
                'temp_max': round(max(day_data['temps']), 1),
                'icon': day_data['icon'],
                'description': day_data['description']
            })
        
        return jsonify({
            'current': current_weather,
            'forecast': forecast
        }), 200
    
    except requests.exceptions.Timeout:
        return jsonify({'error': 'Request timeout. Please try again.'}), 503
    except requests.exceptions.RequestException as e:
        print(f'RequestException: {e}')
        return jsonify({'error': f'Network error: {str(e)}'}), 503
    except Exception as e:
        import traceback
        print(f'Exception: {e}')
        print(traceback.format_exc())
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

if __name__ == '__main__':
    if not OPENWEATHERMAP_API_KEY:
        print('ERROR: OPENWEATHERMAP_API_KEY not set in .env file')
        print('Please create a .env file with your API key. See .env.example for template.')
        exit(1)
    
    print('🌤️  Weather App - Using OpenWeatherMap API')
    print(f'API Key: {OPENWEATHERMAP_API_KEY[:10]}...')
    app.run(debug=True, host='localhost', port=5000)
