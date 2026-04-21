# 🌤️ Flask Weather App

A modern, responsive web application built with Flask that displays current weather conditions and 5-day forecasts using the OpenWeatherMap API.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Flask](https://img.shields.io/badge/Flask-2.3.3-green)
![OpenWeatherMap](https://img.shields.io/badge/API-OpenWeatherMap-orange)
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
- **Live API Integration**: Powered by OpenWeatherMap for real, accurate weather data

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| **Backend** | Flask 2.3.3 |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript |
| **Weather API** | OpenWeatherMap API |
| **Styling** | Custom CSS with gradient design |
| **Python Version** | 3.8+ |
| **Package Manager** | pip |

---

## 📋 Requirements

- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, Safari, Edge)
- OpenWeatherMap API Key (free tier available)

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

### 3. Get an OpenWeatherMap API Key

1. Visit [OpenWeatherMap](https://openweathermap.org/api)
2. Sign up for a free account
3. Copy your API key from the API keys section
4. **Note:** New API keys take 10-15 minutes to activate

### 4. Create Environment Configuration

```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your API key
# OPENWEATHERMAP_API_KEY=your_key_here
```

### 5. Create a Virtual Environment (Recommended)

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

### 6. Install Dependencies

```bash
pip install -r requirements.txt
```

### 7. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

### 8. Open in Browser

Navigate to:
```
http://localhost:5000
```

---

## 📁 Project Structure

```
Flask Weather app/
├── app.py                    # Main Flask application with OpenWeatherMap API integration
├── requirements.txt          # Python dependencies
├── .gitignore               # Git ignore rules
├── .env.example             # Example environment variables template
├── .env                     # Local environment configuration (not committed)
└── static/
    ├── index.html           # Main HTML template
    ├── style.css            # Styling and responsive design
    └── script.js            # Client-side logic and API interactions
```

---

## 🌍 Search Any City Worldwide

Unlike the previous version, this app now uses real OpenWeatherMap API and supports **any city in the world**:

- 🇬🇧 London
- 🇯🇵 Tokyo
- 🇮🇳 Mumbai
- 🇧🇷 São Paulo
- 🇮🇹 Rome
- 🇪🇬 Cairo
- 🇦🇺 Sydney
- ... and thousands more!

---

## 📡 API Integration

### OpenWeatherMap API Endpoints Used

The app uses two endpoints from OpenWeatherMap:

**Current Weather:**
```
GET https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric
```

**5-Day Forecast:**
```
GET https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric
```

### Backend API Endpoint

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
    "temp": 15.5,
    "temp_min": 12.3,
    "temp_max": 18.7,
    "description": "Partly cloudy",
    "humidity": 72,
    "wind_speed": 4.2,
    "icon": "02d"
  },
  "forecast": [
    {
      "date": "2026-04-22",
      "temp_min": 11.2,
      "temp_max": 16.8,
      "description": "Rainy",
      "icon": "09d"
    },
    // ... 4 more days
  ]
}
```

**Response (Error - 404):**
```json
{
  "error": "City \"InvalidCity\" not found"
}
```

---

## 🎨 User Interface Features

### Search Section
- City search input with real-time validation
- Recent searches dropdown for quick access
- Clear history button

### Current Weather Display
- Large temperature display with unit indicator
- Weather description and icon from OpenWeatherMap
- Humidity percentage
- Wind speed in m/s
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

Edit `.env` and add your API key:
```
OPENWEATHERMAP_API_KEY=your_api_key_here
FLASK_ENV=development
FLASK_DEBUG=True
```

**Important:** The `.env` file is in `.gitignore` and won't be committed to GitHub for security.

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| **API Key Invalid (401)** | API keys take 10-15 minutes to activate after creation. Please wait. |
| **City Not Found** | Verify the city name spelling. Use English city names for best results. |
| **Port 5000 already in use** | Change port in `app.py`: `app.run(port=5001)` |
| **Module not found error** | Activate virtual environment and reinstall: `pip install -r requirements.txt` |
| **CSS/JS not loading** | Clear browser cache (Ctrl+Shift+Del) and reload |
| **No weather data displayed** | Check that your `.env` file has the correct OpenWeatherMap API key |

---

## 📝 Usage Examples

### Search for Weather
1. Enter a city name (e.g., "London", "Tokyo", "New York")
2. Click "Search" or press Enter
3. View current weather and 5-day forecast

### Toggle Temperature Units
1. Click the **°C / °F** button in the top right
2. All temperatures instantly convert and preference is saved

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
- [OpenWeatherMap API Docs](https://openweathermap.org/api)
- [JavaScript Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)
- [CSS Responsive Design](https://developer.mozilla.org/en-US/docs/Learn/CSS/CSS_layout/Responsive_Design)
- [LocalStorage API](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage)

---

## 📧 Contact & Support

For questions or feedback, please open an issue in the repository.

---

## 🚀 Quick Start Recap

```bash
# Clone and navigate
git clone https://github.com/OmkarSolse99/Getting_Started.git
cd Getting_Started/"Flask Weather app"

# Setup
cp .env.example .env
# Edit .env with your OpenWeatherMap API key

python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt

# Run
python app.py

# Visit http://localhost:5000
```

---

## 🎉 Changelog

### v2.0 - OpenWeatherMap API Integration
- ✅ Replaced mock data with real OpenWeatherMap API
- ✅ Support for any city worldwide
- ✅ Real-time weather data
- ✅ Accurate 5-day forecasts
- ✅ Enhanced error handling

### v1.0 - Initial Release
- ✅ Mock weather app prototype
- ✅ Search history feature
- ✅ Temperature unit toggle
- ✅ Responsive design

---

Happy weather tracking! 🌤️
