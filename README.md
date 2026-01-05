# Weather Notifier

A simple Python script that fetches the current weather for a specified city and displays a system notification.

## Features
- Fetches real-time weather data from OpenWeatherMap.
- Displays desktop notifications with temperature and condition.
- Configurable via environment variables.

## Prerequisites
- Python 3.x
- [OpenWeatherMap API Key](https://openweathermap.org/api)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/weather-notifier.git
   cd weather-notifier
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Set your API Key:
   ```bash
   # Windows (Command Prompt)
   set OPENWEATHER_API_KEY=your_api_key_here
   
   # Windows (PowerShell)
   $env:OPENWEATHER_API_KEY="your_api_key_here"
   ```

2. Run the script:
   ```bash
   python weather_notifier.py
   ```

   Or simply double-click `run_weather.bat` (Windows only).

## Configuration
- **API Key**: Set the `OPENWEATHER_API_KEY` environment variable.
- **City**: Currently defaults to "New Delhi". You can modify the `CITY` constant in `weather_notifier.py`.

## License
MIT
