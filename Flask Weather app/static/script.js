// State management
const weatherState = {
    currentWeather: null,
    forecast: null,
    isCelsius: localStorage.getItem('temperatureUnit') !== 'fahrenheit',
    searchHistory: JSON.parse(localStorage.getItem('searchHistory')) || []
};

// DOM Elements
const cityInput = document.getElementById('cityInput');
const searchBtn = document.getElementById('searchBtn');
const unitToggle = document.getElementById('unitToggle');
const errorMessage = document.getElementById('errorMessage');
const loading = document.getElementById('loading');
const currentWeatherSection = document.getElementById('currentWeather');
const forecastSection = document.getElementById('forecastSection');
const historyDropdown = document.getElementById('historyDropdown');
const clearHistoryBtn = document.getElementById('clearHistoryBtn');

// Event Listeners
searchBtn.addEventListener('click', handleSearch);
cityInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') handleSearch();
});
unitToggle.addEventListener('click', toggleTemperatureUnit);
historyDropdown.addEventListener('change', handleHistorySelect);
clearHistoryBtn.addEventListener('click', clearSearchHistory);

/**
 * Convert Celsius to Fahrenheit
 */
function celsiusToFahrenheit(celsius) {
    return (celsius * 9/5) + 32;
}

/**
 * Format temperature based on current unit
 */
function formatTemperature(celsius) {
    if (weatherState.isCelsius) {
        return Math.round(celsius);
    } else {
        return Math.round(celsiusToFahrenheit(celsius));
    }
}

/**
 * Handle search button click
 */
async function handleSearch() {
    const city = cityInput.value.trim();
    
    if (!city) {
        showError('Please enter a city name');
        return;
    }
    
    await fetchWeather(city);
}

/**
 * Fetch weather data from backend API
 */
async function fetchWeather(city) {
    try {
        showLoading(true);
        hideError();
        
        const response = await fetch('/api/weather', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ city })
        });
        
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.error || 'Failed to fetch weather');
        }
        
        const data = await response.json();
        weatherState.currentWeather = data.current;
        weatherState.forecast = data.forecast;
        
        // Add to search history
        addToSearchHistory(city);
        
        // Update UI
        displayCurrentWeather();
        displayForecast();
        
        // Clear input
        cityInput.value = '';
        
    } catch (error) {
        showError(error.message || 'An error occurred. Please try again.');
    } finally {
        showLoading(false);
    }
}

/**
 * Display current weather
 */
function displayCurrentWeather() {
    if (!weatherState.currentWeather) return;
    
    const current = weatherState.currentWeather;
    const iconUrl = `https://openweathermap.org/img/wn/${current.icon}@4x.png`;
    
    document.getElementById('cityName').textContent = 
        `${current.city}, ${current.country}`;
    document.getElementById('temperature').textContent = 
        formatTemperature(current.temp);
    document.getElementById('unitDisplay').textContent = 
        weatherState.isCelsius ? '°C' : '°F';
    document.getElementById('weatherDescription').textContent = 
        current.description;
    document.getElementById('weatherIcon').src = iconUrl;
    document.getElementById('humidity').textContent = 
        `${current.humidity}%`;
    document.getElementById('windSpeed').textContent = 
        `${current.wind_speed} m/s`;
    document.getElementById('tempRange').textContent = 
        `${formatTemperature(current.temp_min)}° - ${formatTemperature(current.temp_max)}°`;
    
    currentWeatherSection.classList.remove('hidden');
}

/**
 * Display 5-day forecast
 */
function displayForecast() {
    if (!weatherState.forecast || weatherState.forecast.length === 0) return;
    
    const forecastContainer = document.getElementById('forecastContainer');
    forecastContainer.innerHTML = '';
    
    weatherState.forecast.forEach(day => {
        const iconUrl = `https://openweathermap.org/img/wn/${day.icon}@2x.png`;
        const forecastItem = document.createElement('div');
        forecastItem.className = 'forecast-item';
        forecastItem.innerHTML = `
            <div class="forecast-date">${formatDate(day.date)}</div>
            <img src="${iconUrl}" alt="${day.description}" class="forecast-icon">
            <div class="forecast-description">${day.description}</div>
            <div class="forecast-temps">
                <span class="forecast-temp-min">${formatTemperature(day.temp_min)}°</span>
                <span> - </span>
                <span class="forecast-temp-max">${formatTemperature(day.temp_max)}°</span>
            </div>
        `;
        forecastContainer.appendChild(forecastItem);
    });
    
    forecastSection.classList.remove('hidden');
}

/**
 * Format date to readable format
 */
function formatDate(dateString) {
    const date = new Date(dateString + 'T00:00:00');
    const options = { month: 'short', day: 'numeric' };
    return date.toLocaleDateString('en-US', options);
}

/**
 * Toggle temperature unit
 */
function toggleTemperatureUnit() {
    weatherState.isCelsius = !weatherState.isCelsius;
    localStorage.setItem('temperatureUnit', 
        weatherState.isCelsius ? 'celsius' : 'fahrenheit');
    
    // Refresh display if weather is loaded
    if (weatherState.currentWeather) {
        displayCurrentWeather();
        displayForecast();
    }
}

/**
 * Add city to search history
 */
function addToSearchHistory(city) {
    // Remove if already exists
    weatherState.searchHistory = weatherState.searchHistory.filter(
        c => c.toLowerCase() !== city.toLowerCase()
    );
    
    // Add to beginning (most recent first)
    weatherState.searchHistory.unshift(city);
    
    // Limit to 10 items
    if (weatherState.searchHistory.length > 10) {
        weatherState.searchHistory.pop();
    }
    
    // Save to localStorage
    localStorage.setItem('searchHistory', 
        JSON.stringify(weatherState.searchHistory));
    
    // Update dropdown
    updateHistoryDropdown();
}

/**
 * Update history dropdown
 */
function updateHistoryDropdown() {
    const currentValue = historyDropdown.value;
    
    // Clear existing options (keep first placeholder)
    while (historyDropdown.options.length > 1) {
        historyDropdown.remove(1);
    }
    
    // Add history items
    weatherState.searchHistory.forEach(city => {
        const option = document.createElement('option');
        option.value = city;
        option.textContent = city;
        historyDropdown.appendChild(option);
    });
    
    historyDropdown.value = currentValue;
}

/**
 * Handle history selection
 */
function handleHistorySelect() {
    const selectedCity = historyDropdown.value;
    if (selectedCity) {
        cityInput.value = selectedCity;
        fetchWeather(selectedCity);
        historyDropdown.value = '';
    }
}

/**
 * Clear search history
 */
function clearSearchHistory() {
    if (confirm('Are you sure you want to clear search history?')) {
        weatherState.searchHistory = [];
        localStorage.removeItem('searchHistory');
        updateHistoryDropdown();
    }
}

/**
 * Show error message
 */
function showError(message) {
    errorMessage.textContent = message;
    errorMessage.classList.remove('hidden');
}

/**
 * Hide error message
 */
function hideError() {
    errorMessage.classList.add('hidden');
}

/**
 * Show/hide loading indicator
 */
function showLoading(isLoading) {
    if (isLoading) {
        loading.classList.remove('hidden');
    } else {
        loading.classList.add('hidden');
    }
}

/**
 * Initialize app
 */
function init() {
    updateHistoryDropdown();
    
    // Focus on input for better UX
    cityInput.focus();
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', init);
