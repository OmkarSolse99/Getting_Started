# 🌤️ Flask Weather App

A modern, responsive web application built with Flask that displays current weather conditions and 5-day forecasts. Uses mock data for demonstration purposes (no API key required).

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Flask](https://img.shields.io/badge/Flask-2.3.3-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## ✨ Features

- **Real-time Weather Display**: Shows current temperature, weather description, humidity, and wind speed
- **5-Day Forecast**: Displays daily weather predictions with high/low temperatures
- **Search History**: Stores up to 10 recent city searches with quick re-search functionality
- **Temperature Unit Toggle**: Switch between Celsius (°C) and Fahrenheit (°F) on the fly
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Weather Icons**: Visual weather condition indicators using OpenWeatherMap icon standards
- **Persistent Storage**: Uses browser localStorage to maintain search history and temperature preferences
- **No API Key Required**: Works with mock data for immediate testing

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| **Backend** | Flask 2.3.3 |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript |
| **Styling** | Custom CSS with gradient design |
| **Python Version** | 3.8+ |
| **Package Manager** | pip |

---

## 📋 Requirements

- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, Safari, Edge)

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/OmkarSolse99/Getting_Started.git
cd Getting_Started
```

### 2. Navigate to the Project Directory

```bash
cd "Flask Weather app"
```

### 3. Create a Virtual Environment (Recommended)

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

### 6. Open in Browser

Navigate to:
```
http://localhost:5000
```

---

## 📁 Project Structure

```
Flask Weather app/
├── app.py                    # Main Flask application
├── requirements.txt          # Python dependencies
├── .gitignore               # Git ignore rules
├── .env.example             # Example environment variables
└── static/
    ├── index.html           # Main HTML template
    ├── style.css            # Styling and responsive design
    └── script.js            # Client-side logic
```

---

## 🎯 Available Cities (Mock Data)

The app includes mock weather data for these cities:

- 🇬🇧 London
- 🇫🇷 Paris
- 🇺🇸 New York
- 🇯🇵 Tokyo
- 🇦🇺 Sydney
- 🇦🇪 Dubai
- 🇨🇦 Toronto

Start by searching for any of these cities to see the app in action!

---

## 📡 API Endpoints

### Get Weather Data

**Endpoint:** `POST /api/weather`

**Request:**
```json
{
  "city": "London"
}
```

**Response (Success - 200):**
```json
{
  "current": {
    "city": "London",
    "country": "GB",
    "temp": 15,
    "temp_min": 12,
    "temp_max": 18,
    "description": "Cloudy",
    "humidity": 72,
    "wind_speed": 4.2,
    "icon": "04d"
  },
  "forecast": [
    {
      "date": "2026-04-22",
      "temp_min": 9,
      "temp_max": 15,
      "description": "Sunny",
      "icon": "01d"
    }
    // ... 4 more days
  ]
}
```

**Response (Error - 404):**
```json
{
  "error": "City \"InvalidCity\" not found in our mock database. Try: London, Paris, New York, Tokyo, Sydney, Dubai, or Toronto"
}
```

---

## 🎨 User Interface Features

### Search Section
- City search input with validation
- Recent searches dropdown for quick access
- Clear history button

### Current Weather Display
- Large temperature display with unit indicator
- Weather description and icon
- Humidity percentage
- Wind speed
- Temperature range (min/max)

### 5-Day Forecast
- Daily cards showing:
  - Date
  - Weather icon
  - High/low temperatures
  - Weather condition

### Unit Toggle
- Easy switch between °C and °F
- Automatic conversion of all temperatures
- Preference saved in browser

---

## 💾 Browser Storage

The app uses `localStorage` to persist:
- **Search History**: Last 10 searched cities
- **Temperature Unit**: Selected unit preference (°C or °F)

This data persists even after closing and reopening the browser.

---

## 🔧 Configuration

### Environment Variables

Create a `.env` file based on `.env.example`:

```bash
cp .env.example .env
```

Current environment variables:
```
FLASK_ENV=development
FLASK_DEBUG=True
```

---

## 🚢 Upgrading to Real Weather API

To switch from mock data to real OpenWeatherMap API:

1. **Get an API Key**
   - Visit [OpenWeatherMap](https://openweathermap.org/api)
   - Sign up for a free account
   - Copy your API key

2. **Update `.env` file**
   ```
   OPENWEATHERMAP_API_KEY=your_api_key_here
   ```

3. **Replace mock data logic in `app.py`** with actual API calls to OpenWeatherMap

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| **Port 5000 already in use** | Change port in `app.py`: `app.run(port=5001)` |
| **Module not found error** | Activate virtual environment and reinstall: `pip install -r requirements.txt` |
| **CSS/JS not loading** | Clear browser cache (Ctrl+Shift+Del) and reload |
| **City not found in dropdown** | Search history clears when you click "Clear History" button |

---

## 📝 Usage Examples

### Search for Weather
1. Enter a city name from the available list
2. Click "Search" or press Enter
3. View current weather and forecast

### Toggle Temperature Units
1. Click the **°C / °F** button in the top right
2. All temperatures instantly convert

### View Search History
1. Click the "Recent Cities" dropdown
2. Select a previously searched city
3. Weather data loads immediately

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make your changes and commit: `git commit -m 'Add new feature'`
4. Push to the branch: `git push origin feature/your-feature`
5. Submit a pull request

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 🎓 Learning Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [JavaScript Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)
- [CSS Responsive Design](https://developer.mozilla.org/en-US/docs/Learn/CSS/CSS_layout/Responsive_Design)
- [LocalStorage API](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage)

---

## 📧 Contact & Support

For questions or feedback, please open an issue in the repository.

---

## 🎉 Quick Start Recap

```bash
# Clone and navigate
git clone https://github.com/OmkarSolse99/Getting_Started.git
cd Getting_Started/"Flask Weather app"

# Setup
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt

# Run
python app.py

# Visit http://localhost:5000
```

Happy weather tracking! 🌤️
